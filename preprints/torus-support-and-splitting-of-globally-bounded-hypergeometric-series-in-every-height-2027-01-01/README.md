# [Torus support and splitting of globally bounded hypergeometric series in every height](paper.pdf)

[M0088](../../CONTENTS.md#m0088) · Preprint · 1 January 2027

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

We propose a reduction for nonresonant rational hypergeometric series of arbitrary rank at fixed height $h$.

A compressed family with at least $h-1$ independent parameters, counting the cut, either supplies a diagonal in $h+1$ rational variables or gives a Hadamard factorization of the normalized series into two globally bounded kernels of smaller heights. At height three only the first outcome occurs. At every fixed height the remaining problems reduce recursively to finitely many geometric realizations of fixed variations on tori of dimension at most $h-2$. The principle in the proof is that a proper support in a Mellin transform of Euler characteristic one either forces a smaller torus or splits off a hypergeometric factor. The remaining geometric realizations are not proved here.

The full Christol conjecture remains open in this work. ChatGPT generated the arguments and manuscript. No independent human peer review, formal verification or priority claim.

## Verification

- No associated Lean proof.

## Related work

- [M0084 · Torus deformations and rational diagonals of hypergeometric series](../../preprints/torus-deformations-and-rational-diagonals-of-hypergeometric-series-2026-12-31/README.md)
- [M0086 · Short coset expansions and hypergeometric diagonals of height three](../../preprints/short-coset-expansions-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md)
- [M0083 · Two Kummer twists and hypergeometric diagonals of height three](../../preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
