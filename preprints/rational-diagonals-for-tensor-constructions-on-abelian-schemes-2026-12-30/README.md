# [Rational diagonals for tensor constructions on abelian schemes](paper.pdf)

[M0077](../../CONTENTS.md#m0077) · Preprint · 30 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

Assume that the solution system of a globally bounded series occurs in tensor constructions on first cohomology of abelian schemes over a curve after finite base change.

Using the arithmetic criterion of M0069, the paper derives the rational diagonal conclusion for differential order at most 19, ambient abelian dimension at most five or toric rank at most three. It also treats unrestricted orders under the stated endomorphism or representation hypotheses, including the families of M0071.

The conclusions depend on preprint inputs, including M0064 through M0069. The rank-four system of M0059 does not admit this abelian tensor realization. The paper gives a separate degree-two application under the limit hypothesis of M0069. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [abelian_widths.py](../../checks/abelian_widths.py)

## Related work

- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0071 · Odd toric rank and the standard conjectures on abelian families](../../preprints/odd-toric-rank-and-the-standard-conjectures-on-abelian-families-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0076 · Surface realizations of a rank-four hypergeometric series](../../preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
