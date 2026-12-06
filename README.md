# Codeword Research

Constant-weight code constructions by **Apple Lamps**, using **Neon, a Gemini model**, to search for larger codes.

## Best construction: A(32,12,15) ≥ 646

**646 distinct 32-bit words, exactly 15 ones per word, and at least 12 differing bits between any pair.** The full construction is public and can be checked without the search solver.

[Download the 646 codewords](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/a32.12.15.646.hex) · [Python verifier](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/verify_646.py) · [SHA-256](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/SHA256SUMS.txt) · [How Neon reached 646](results/a32.12.15-646.md)

**Benchmark:** [Brouwer’s distance-12 table](https://aeb.win.tue.nl/codes/Andw.html#d12) listed Aleksander Allen’s 640-word lower bound when checked on December 6, 2026 (UTC). This construction adds six words over that listed result. It establishes a lower bound, not an optimum.

## Verify it yourself

Download the hex file and verifier above into the same directory, then run:

```sh
python verify_646.py a32.12.15.646.hex
```

The verifier should report **PASS**, **208,335 pairs**, and a **minimum distance of 12**. It prints the SHA-256 for comparison with the release checksum. Each line of the hex file is one 32-bit word, with leading zeroes retained.

| Hamming distance | Pairs |
| ---: | ---: |
| 12 | 55,017 |
| 16 | 108,295 |
| 20 | 44,006 |
| 24 | 1,017 |

## Results archive

| Construction | Status | Artifacts |
| --- | --- | --- |
| **A(32,12,15) ≥ 646** | Best released here | [Release](https://github.com/AppleLamps/codeword-research/releases/tag/a32.12.15-646) · [Search notes](results/a32.12.15-646.md) |
| **A(32,12,15) ≥ 642** | Earlier verified construction | [Release and verifier](https://github.com/AppleLamps/codeword-research/releases/tag/a32.12.15-642) |
| Seven alternative 646-word checkpoints | Verified; same lower bound | [Codewords and checksums](results/a32.12.15-646-checkpoints/) |
| 607-word Gold-code pair | Verified alternate construction; below 646 | [Certificate and replay](results/a32.12.15-607-gold-pair/) |

New constructions go in the results archive once the full word list passes an independent check. Use the [result template](RESULT-TEMPLATE.md) for new write-ups.
