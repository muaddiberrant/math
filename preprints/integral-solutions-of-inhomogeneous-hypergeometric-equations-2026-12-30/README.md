# [Integral solutions of inhomogeneous hypergeometric equations](paper.pdf)

[M0072](../../CONTENTS.md#m0072) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

Let $L$ be a balanced hypergeometric operator with rational parameters and no upper and lower pair congruent modulo integers. The proposed splitting theorem says that if $Lf=g$ with $g$ rational has a Laurent solution at an algebraic point integral outside a fixed finite set of places, then it has a rational particular solution.

If no rational particular solution exists, denominators appear by degree $Cp$ in a specified progression of primes. Under an additional numerical condition, at every sufficiently large prime one sees a denominator divisible by $p^j$ by degree $Cp^j$ for every $j\ge1$. Section 5 gives a case of André’s conjecture at zero. For the rank-four operator in M0059, Section 6 allows any rational power of $1-t$ times a rational right-hand side and reduces diagonality to the homogeneous branch.

The diagonal for that homogeneous rank-four series and both general conjectures remain open here. The height-two diagonal corollary uses Jordan’s Theorem A. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No independent human review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [inhomogeneous_jets.py](../../checks/inhomogeneous_jets.py)

## Related work

- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
