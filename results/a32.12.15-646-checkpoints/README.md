# Alternative 646-word constructions

The [original 646 release](https://github.com/AppleLamps/codeword-research/releases/tag/a32.12.15-646) is the lead result. These seven additional checkpoints are distinct from it and from one another. Each has 646 distinct 32-bit words of weight 15, and all 208,335 pairwise distances were independently checked; the minimum is 12 for each. They are alternative witnesses for the same lower bound, not improvements or proofs of optimality.

| Codewords | Origin |
| --- | --- |
| [Antigravity replay](a32.12.15.646.C83_2g16_c0_35.hex) | Independently recovered from the staged Antigravity search; 70 words differ from the original |
| [Gemini hybrid](ab_k3_s1001_646.hex) | Contains one word outside the affine coset of the published code, `33A7B142` |
| [Seed 1](k2_seed1_646.hex), [2](k2_seed2_646.hex), [3](k2_seed3_646.hex), [4](k2_seed4_646.hex), [5](k2_seed5_646.hex) | Gemini two-drop checkpoints; 13 to 19 replacements each relative to the original, all within its affine coset |

Download the [original verifier](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/verify_646.py) and run `python verify_646.py k2_seed1_646.hex` (substitute the file you want). Compare the SHA-256 with [the checksums](SHA256SUMS.txt). The original release has its own checksum.
