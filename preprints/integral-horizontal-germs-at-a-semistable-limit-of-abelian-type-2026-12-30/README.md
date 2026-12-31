# [Integral horizontal germs at a semistable limit of abelian type](paper.pdf)

[M0069](../../CONTENTS.md#m0069) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

Consider a tensor subquotient of smooth projective Gauss–Manin cohomology over a number field. At a strictly semistable boundary, assume the weight-graded limit motives are of abelian type. The proposed algebraicity criterion uses the tensor estimate of M0064 and finite local monodromy on the entire solution system. It needs no diagonal presentation.

For a nonalgebraic horizontal germ in this setting, a denominator appears by order $Cp$ at places of positive lower weighted density. For irreducible systems with connected monodromy the paper also gives a criterion in the presence of logarithms. In the split Tate case, bounded initial vectors are exactly the image of the highest nonzero power of the monodromy logarithm, without using M0064.

The paper includes applications to curves and polarized K3 families and an exact denominator calculation for a product of two elliptic systems. The diagonal conclusion requires a projective realization in the specified middle degree. The general conjectures of André and Christol remain open here. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [semistable_jets.py](../../checks/semistable_jets.py)

## Related work

- [M0065 · Taylor denominators for Gauss–Manin connections with a fibre of abelian type](../../preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md)
- [M0064 · A rank bound for the conjugate filtration on abelian varieties](../../preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
