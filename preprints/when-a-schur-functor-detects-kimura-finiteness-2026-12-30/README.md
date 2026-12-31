# [When a Schur functor detects Kimura finiteness](paper.pdf)

[M0054](../../CONTENTS.md#m0054) · Preprint · December 30, 2026

**Chow motives** · Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

## Abstract

For a rational complex Chow motive, the paper detects Kimura finiteness from a single Schur image whose Betti realization is nonzero.

It gives a larger range of partitions under a sign hypothesis, a polynomial relation for parity lifts and a tensor product criterion when both realizations are nonzero.

The formal boundary examples use complexes outside Chow motives. The general finiteness conjecture remains open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [schur_checks.py](../../checks/schur_checks.py)

## Related work

- [M0051 · Detecting Kimura finiteness with a single hook Schur functor](../../preprints/detecting-kimura-finiteness-with-a-single-hook-schur-functor-2026-12-30/README.md)
- [M0050 · A Chow-action test without a given parity projector](../../preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
