# [Permutation projectors and numerical vanishing for Chow motives](paper.pdf)

[M0061](../../CONTENTS.md#m0061) · Preprint · December 30, 2026

**Chow motives** · Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

## Abstract

Over the complex numbers, the paper relates universal Kimura finiteness with rational coefficients to the absence of nonzero Chow motives with zero numerical image.

The proposed equivalence tests one rectangular permutation projector per smooth projective variety. A separate growth criterion applies to individual motives.

The proof uses Ayoub’s hypersurface generation and the numerical weight complex. The universal vanishing condition remains open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [permutation_checks.py](../../checks/permutation_checks.py)

## Related work

- [M0054 · When a Schur functor detects Kimura finiteness](../../preprints/when-a-schur-functor-detects-kimura-finiteness-2026-12-30/README.md)
- [M0062 · Detection of zero objects and the Lefschetz standard conjecture](../../preprints/detection-of-zero-objects-and-the-lefschetz-standard-conjecture-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
