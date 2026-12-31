# [A rank bound for the conjugate filtration on abelian varieties](paper.pdf)

[M0064](../../CONTENTS.md#m0064) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

Let $D$ be a fixed subspace of first de Rham cohomology of an abelian variety over a number field.

The paper proposes that the upper prime-weighted mean dimension of its intersection after reduction with the Frobenius image is at most $\dim(D)/2$. The leading constant is attained in every dimension. A tensor extension gives the vanishing in the above-middle range of Ogus’s conjugate-filtration problem for cohomology of abelian type.

The argument uses jet interpolation on an additive extension and estimates from arithmetic geometry. It leaves the middle-index algebraicity problem open. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [conjugate_rank.py](../../checks/conjugate_rank.py)

## Related work

- [M0065 · Taylor denominators for Gauss–Manin connections with a fibre of abelian type](../../preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md)
- [M0040 · Frobenius shifts and dyadic rigidity in an Apéry-like recurrence](../../preprints/frobenius-shifts-and-dyadic-rigidity-in-an-apery-like-recurrence-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
