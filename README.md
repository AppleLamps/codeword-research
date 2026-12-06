# Codeword Research

[Public research page](https://applelamps.github.io/codeword-research/)

## 646 codewords for A(32,12,15)

**Best construction in this repository: 646 words.** Each word is 32 bits long and contains exactly 15 ones. Every pair differs in at least 12 positions. This proves **A(32,12,15) ≥ 646**, not that 646 is the maximum.

[Download the codewords](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/a32.12.15.646.hex) · [Download the verifier](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/verify_646.py) · [SHA-256 checksum](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/SHA256SUMS.txt) · [Construction notes](results/a32.12.15-646.md)

## Verify the result

Put the codewords and the verifier in the same folder and run with Python 3.10 or newer:

```sh
python verify_646.py a32.12.15.646.hex
```

The verifier checks every word and all **208,335 pairs**, reports a **minimum distance of 12**, and prints the file’s SHA-256. No search solver or third-party Python package is needed. Each line of the hex file is one codeword, with leading zeroes preserved.

| Hamming distance | Number of pairs |
| ---: | ---: |
| 12 | 55,017 |
| 16 | 108,295 |
| 20 | 44,006 |
| 24 | 1,017 |

## Browse the other constructions

| Result | What’s available |
| --- | --- |
| [Seven alternative 646s](results/a32.12.15-646-checkpoints/) | Distinct verified codeword lists and checksums. Together with the original, there are eight 646s. |
| [642-word construction](https://github.com/AppleLamps/codeword-research/releases/tag/a32.12.15-642) | An earlier verified release with its own verifier. |
| [607-word Gold-code pair](results/a32.12.15-607-gold-pair/) | A separate Antigravity experiment. The included Python replay rebuilds the certificate byte for byte. |

Research by **Apple Lamps**. The original 646 search used **Gemini Neon**; Antigravity was used for separate construction experiments. For future entries, see the [result template](RESULT-TEMPLATE.md).
