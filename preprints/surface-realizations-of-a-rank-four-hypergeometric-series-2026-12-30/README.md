# [Surface realizations of a rank-four hypergeometric series](paper.pdf)

[M0076](../../CONTENTS.md#m0076) · Preprint · 30 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

For the rank-four series of M0059, the paper studies restrictions on families of surfaces whose second cohomology contains the dual solution system.

In the original parameter, on a smooth total space the fibre at infinity has proposed log canonical threshold at most $1/15$. For degree-$d$ hypersurfaces in projective three-space this forces $d\ge45$ under the stated smoothness hypotheses. Separate tests concern four-variable rational denominators and cyclic algebraic integrals with coupled variables.

The genus bound also appears in M0069. The explicit CM curve in the final section gives the Hodge shifts on the degree-four summand, leaving its divisor support and the rational diagonal open. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [rank_four_surfaces.py](../../checks/rank_four_surfaces.py)

## Related work

- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0077 · Rational diagonals for tensor constructions on abelian schemes](../../preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
