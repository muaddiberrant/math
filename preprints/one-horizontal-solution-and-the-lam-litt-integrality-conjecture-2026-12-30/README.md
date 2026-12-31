# [One horizontal solution and the Lam–Litt integrality conjecture](paper.pdf)

[M0074](../../CONTENTS.md#m0074) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

Consider an absolutely irreducible rank-two connection over a number field on the three-punctured line. Suppose its determinant is regular singular with finite monodromy and at least one local monodromy has a repeated eigenvalue. At an algebraic ordinary point, the paper gives an argument that every nonzero algebraic initial vector produces a Taylor denominator by degree $Cp$ at infinitely many finite places of residue characteristic $p$.

The paper reduces the general linear question to a rational test on one column, allowing the rank to increase. It also treats certain Gauss–Manin tensors and relates a lift of the reduced kernel line to divisibility of the full derivative matrix. A fixed Legendre system exhibits a sharp loss of one power of $p$.

The full Lam–Litt conjecture remains open in this work. Proposition 9.1 assumes the fixed-line estimate of M0064. Theorem 10.1 assumes the quantitative splitting assertion of M0072. ChatGPT generated the arguments, text and finite checks. Internal AI review only. No independent human verification or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [horizontal_tensors.py](../../checks/horizontal_tensors.py), [horizontal_lifts.py](../../checks/horizontal_lifts.py), [horizontal_legendre.py](../../checks/horizontal_legendre.py)

## Related work

- [M0064 · A rank bound for the conjugate filtration on abelian varieties](../../preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/README.md)
- [M0065 · Taylor denominators for Gauss–Manin connections with a fibre of abelian type](../../preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md)
- [M0072 · Integral solutions of inhomogeneous hypergeometric equations](../../preprints/integral-solutions-of-inhomogeneous-hypergeometric-equations-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
