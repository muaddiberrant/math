# [Symmetry of zero-cycles on K3 surfaces with cyclotomic action](paper.pdf)

[M0063](../../CONTENTS.md#m0063) · Preprint · December 30, 2026

**Chow motives** · Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

## Abstract

The paper addresses Voisin’s conjecture that degree-zero zero-cycles on a complex projective K3 surface commute under exterior product.

It gives an integral proof when a finite-order automorphism acts on the holomorphic two-form with order divisible by an odd prime. The argument also treats Gaussian multiplication in transcendental rank at most ten and rank twelve with determinant class −1. It gives a mixed-surface identity and a Chow factorization through twisted surfaces.

The transfer uses the internal preprint M0056 and Huybrechts’s motivic isogeny theorem. The case of arbitrary K3 surfaces remains open here. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [voisin_checks.py](../../checks/voisin_checks.py)

## Related work

- [M0056 · Cyclotomic periods and Chow motives of K3 surfaces](../../preprints/cyclotomic-periods-and-chow-motives-of-k3-surfaces-2026-12-30/README.md)
- [M0050 · A Chow-action test without a given parity projector](../../preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
