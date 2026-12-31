# [Algebraic tensors and finite image objects on powers of a K3 surface](paper.pdf)

[M0066](../../CONTENTS.md#m0066) · Preprint · December 30, 2026

**Chow motives** · Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

## Abstract

Let $S$ be a complex projective K3 surface of transcendental rank $r$.

Algebraic Betti classes on all powers are generated from the $r$th power by products, permutations, contractions and restriction to points. For disjoint products up to permutation, at most 63 factors suffice. The paper locates square-trivial objects on the $r$th power and describes a volume obstruction under algebraicity of totally real multiplication.

The bounds do not determine the algebraic classes or settle Kahn’s conjecture. The finite check concerns abstract orbits only. ChatGPT generated the arguments, manuscript and check. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [volume_orbits.py](../../checks/volume_orbits.py)

## Related work

- [M0055 · Even tensor degrees and square-trivial Chow motives](../../preprints/even-tensor-degrees-and-square-trivial-chow-motives-2026-12-30/README.md)
- [M0054 · When a Schur functor detects Kimura finiteness](../../preprints/when-a-schur-functor-detects-kimura-finiteness-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
