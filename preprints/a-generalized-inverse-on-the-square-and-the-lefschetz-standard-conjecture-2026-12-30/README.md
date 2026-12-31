# [A generalized inverse on the square and the Lefschetz standard conjecture](paper.pdf)

[M0060](../../CONTENTS.md#m0060) · Preprint · December 30, 2026

**Chow motives** · Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

## Abstract

For a polarized smooth complex projective variety, the paper asks whether one algebraic inner inverse on the square suffices for the Lefschetz standard conjecture on the variety.

The proposed equivalence uses an inverse on total cohomology without assuming algebraic parity projectors. A second criterion compares numerical traces with a bound from Betti numbers.

The argument builds on Wang’s square and rank methods. General existence of the inverse and equality in the bound remain open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [square_checks.py](../../checks/square_checks.py)

## Related work

- [M0062 · Detection of zero objects and the Lefschetz standard conjecture](../../preprints/detection-of-zero-objects-and-the-lefschetz-standard-conjecture-2026-12-30/README.md)
- [M0055 · Even tensor degrees and square-trivial Chow motives](../../preprints/even-tensor-degrees-and-square-trivial-chow-motives-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
