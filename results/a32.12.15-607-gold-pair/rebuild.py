"""Rebuild and verify the 607-word construction using only the standard library."""
import argparse
from collections import deque
import hashlib
from itertools import combinations
from pathlib import Path
import re

GENERATORS = (
    0x55AA55AA, 0x0F0FF0F0, 0xCC3333CC, 0xA55AA55A, 0x3C3C3C3C,
    0x99A5AA96, 0x217B2E74, 0x3A53F990, 0x3CAA335A, 0xEEE1B444,
)
CERTIFICATE = "a32.12.15.607.D_Gold_x5_pair.hex"
EXPECTED_SHA = "43bbd4b388d5c3eb952b4f62649b41cc27fde3b5a9b0e2a68f5e71a5d04cd5f7"


def maximum_matching(edges, right_size):
    left = [-1] * len(edges)
    right = [-1] * right_size
    for start in range(len(left)):
        queue = deque([start])
        seen_left = {start}
        parent = {}
        while queue:
            u = queue.popleft()
            for v in edges[u]:
                if v in parent:
                    continue
                parent[v] = u
                mate = right[v]
                if mate == -1:
                    while v != -1:
                        u = parent[v]
                        previous = left[u]
                        left[u], right[v] = v, u
                        v = previous
                    queue.clear()
                    break
                if mate not in seen_left:
                    seen_left.add(mate)
                    queue.append(mate)
    return left, right


def check(words, allowed):
    if len(words) != 607 or len(set(words)) != 607 or not set(words) <= allowed:
        raise ValueError("Wrong cardinality, duplicates, or words outside the slices.")
    if any(w.bit_count() != 15 for w in words):
        raise ValueError("Wrong weight.")
    if min((u ^ v).bit_count() for u, v in combinations(words, 2)) != 12:
        raise ValueError("Unexpected minimum distance.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, help="Optional new hex file for the reconstructed set")
    args = ap.parse_args()
    D = {0}
    for g in GENERATORS:
        D |= {w ^ g for w in D}
    assert len(D) == 1024 and min(w.bit_count() for w in D if w) == 12
    A, B = [sorted(w ^ r for w in D if (w ^ r).bit_count() == 15)
            for r in (0x001793D0, 0x001BD2FB)]
    assert (len(A), len(B)) == (572, 510) and not set(A) & set(B)
    edges = [[j for j, b in enumerate(B) if (a ^ b).bit_count() < 12] for a in A]
    left, right = maximum_matching(edges, len(B))
    reach_left = {i for i, v in enumerate(left) if v == -1}
    reach_right = set()
    queue = deque(reach_left)
    while queue:
        u = queue.popleft()
        for v in edges[u]:
            if v == left[u] or v in reach_right:
                continue
            reach_right.add(v)
            mate = right[v]
            if mate >= 0 and mate not in reach_left:
                reach_left.add(mate)
                queue.append(mate)
    cover_size = len(A) - len(reach_left) + len(reach_right)
    matching_size = sum(v != -1 for v in left)
    assert all(u not in reach_left or v in reach_right for u, ns in enumerate(edges) for v in ns)
    assert cover_size == matching_size == 475
    out = sorted([A[u] for u in reach_left] + [w for v, w in enumerate(B) if v not in reach_right])
    allowed = set(A) | set(B)
    check(out, allowed)
    data = Path(__file__).with_name(CERTIFICATE).read_bytes()
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA:
        raise ValueError("Shipped certificate SHA-256 does not match.")
    lines = data.decode("ascii").splitlines()
    if any(not re.fullmatch(r"[0-9A-Fa-f]{8}", line) for line in lines):
        raise ValueError("Expected one eight-digit hexadecimal word per line.")
    check([int(line, 16) for line in lines], allowed)
    print("PASS: two slices (572, 510), exact matching/cover 475, maximum 607.")
    print("Shipped certificate verified; replay is", "identical." if data == encode(out) else "an alternate 607.")
    if args.output:
        with args.output.open("xb") as f:
            f.write(encode(out))


def encode(words):
    return "".join(f"{w:08X}\n" for w in words).encode("ascii")


if __name__ == "__main__":
    main()
