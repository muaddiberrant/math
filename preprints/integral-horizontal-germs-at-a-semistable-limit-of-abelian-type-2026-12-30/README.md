# [Integral horizontal germs at a semistable limit of abelian type](paper.pdf)

[M0069](../../CONTENTS.md#m0069) · Preprint · 30 December 2026 (revision 1)

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

Consider a tensor subquotient of smooth projective Gauss–Manin cohomology over a number field. At a strictly semistable boundary, assume the weight-graded limit motives are of abelian type. The proposed algebraicity criterion uses the tensor estimate of M0064 and finite local monodromy on the entire solution system. It needs no diagonal presentation.

For irreducible systems with connected monodromy the paper gives a criterion for bounded denominators in the presence of logarithms. Section 9 proves agreement with Christol’s integrality test for nonresonant rational hypergeometric equations, including other local eigenlines. Section 10 computes successive denominator jumps along Frobenius orbits and gives all prime exponents of the running denominator for a rank-four companion.

The hypergeometric calculation is independent of M0064. The full geometric criterion retains its hypotheses. A surface realization of the rank-four example in M0059 would require geometric genus at least six. Existence of such a realization and the general conjectures of André and Christol remain open here. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [semistable_jets.py](../../checks/semistable_jets.py), [christol_jumps.py](../../checks/christol_jumps.py)

## Related work

- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md)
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

## Archived files

PDF snapshots include presentation changes. Only revisions stated above count as manuscript revisions.

[dbf898d1](https://github.com/muaddiberrant/math/blob/dbf898d1aec6d33477706c4b8205f67d7dae62ad/preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/paper.pdf)
