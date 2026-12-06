# Codeword Research

An open research project by **Apple Lamps** about a packing problem: **How many binary patterns can you fit under fixed rules while keeping them far enough apart to tell apart?**

[Public research page](https://applelamps.github.io/codeword-research/) · [Download the 646-word construction](https://github.com/AppleLamps/codeword-research/releases/tag/a32.12.15-646)

## What’s a codeword?

A **codeword** is one allowed bit pattern in a code. Think of a code as a list of the patterns you’re allowed to send. If some bits get flipped in transit, spacing the allowed patterns apart helps the receiver recover which one was sent.

A **constant-weight code** gives every pattern the same number of ones. For example, `110000` and `001100` each have weight 2. They differ at four positions, so their **Hamming distance** is 4.

## What this project is trying to do

**A(32,12,15)** asks for the largest possible collection of 32-bit patterns with exactly 15 ones each, where every pair differs in at least 12 positions. More codewords means more distinct messages under the same length, weight, and error-tolerance constraints. At distance 12, a receiver can uniquely recover the transmitted codeword after any five bit flips by choosing the nearest allowed pattern.

This is a mathematical construction and verification project, not a deployed communications system. Constant-weight codes also arise in applications such as [designing frequency-hopping lists for radio networks](https://doi.org/10.3934/amc.2011.5.417).

## Where Andries Brouwer fits in

**Andries E. Brouwer** is a mathematician and professor emeritus at Eindhoven University of Technology whose work includes coding theory and combinatorics. He co-authored the IEEE paper [*A New Table of Constant Weight Codes*](https://research.tue.nl/en/publications/a-new-table-of-constant-weight-codes/) and maintains a [public table of lower and upper bounds](https://aeb.win.tue.nl/codes/Andw.html).

Brouwer maintains the reference table, not this repository. **Apple Lamps maintains this project** and submitted the 646-word construction to Brouwer for consideration. The [public table](https://aeb.win.tue.nl/codes/Andw.html) is the place to check what it currently lists.

## Our best construction: 646 codewords

This construction proves **A(32,12,15) ≥ 646**. It gives an actual list of 646 valid words; it does not prove that a larger list is impossible.

[Codewords](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/a32.12.15.646.hex) · [Python verifier](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/verify_646.py) · [SHA-256 checksum](https://github.com/AppleLamps/codeword-research/releases/download/a32.12.15-646/SHA256SUMS.txt) · [Construction notes](results/a32.12.15-646.md)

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
| [Seven alternate 646s](results/a32.12.15-646-checkpoints/) | Distinct verified codeword lists and checksums. Together with the original, there are eight 646s. |
| [642-word construction](https://github.com/AppleLamps/codeword-research/releases/tag/a32.12.15-642) | An earlier verified release with its own verifier. |
| [607-word Gold-code pair](results/a32.12.15-607-gold-pair/) | A separate Antigravity experiment. The included Python script rebuilds the certificate byte for byte. |

The original 646 search used **Gemini Neon**. Antigravity was used for separate construction experiments. For future entries, see the [result template](RESULT-TEMPLATE.md).
