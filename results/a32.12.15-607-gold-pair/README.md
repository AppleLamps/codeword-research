# Antigravity experiment: a 607-word Gold-code pair

This is a separate construction for A(32,12,15), below the [646-word result](../a32.12.15-646.md). It is the exact maximum within the two specified weight-15 slices, not a global bound.

Start with the binary span of the ten generators in [rebuild.py](rebuild.py). Slice the translates with representatives `001793D0` and `001BD2FB` at weight 15, obtaining 572 and 510 words. A cross-edge marks Hamming distance below 12. Maximum matching has size 475, which is also the minimum vertex-cover size by Koenig's theorem. Taking the complement of a minimum cover leaves 572 + 510 - 475 = 607 words.

- [607-word certificate](a32.12.15.607.D_Gold_x5_pair.hex)
- [SHA-256](SHA256SUMS.txt)
- From this directory, run `python rebuild.py` to reconstruct the two slices, solve the matching, and verify the shipped certificate. Add `--output replay.hex` to save a reconstructed maximum set.

The shipped certificate has 607 distinct length-32 words of weight 15 and minimum pairwise distance 12. The original construction experiment was run in Antigravity and independently checked.
