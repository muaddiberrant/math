# [Frobenius jumps and Galois groups of two hypergeometric series](paper.pdf)

[M0073](../../CONTENTS.md#m0073) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

For Christol’s $\,{}_3F_2$ with upper list $(1,4,5)/9$ and the $\,{}_4F_3$ with upper list $(2,6,8,9)/15$, the paper proposes exact splitting groups and algebraic degrees of their reductions at all sufficiently large primes.

The geometric groups alternate between multiplicative groups and full two-dimensional linear groups over finite fields. The proof treats mixed lists of distinct rational substitutions vanishing at zero. For the rank-four series the individual degree is $p^4-1$ at $p\equiv 7,13\pmod{15}$ and $p^2-1$ in the remaining large prime classes.

The rank-three result addresses the sufficiently-large-prime version of the prediction in Caruso–Fürnsinn–Vargas-Montoya (2.1.11). The individual finite checks through 211 leave a gap to the unspecified asymptotic threshold. The rank-four rational diagonal remains open. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [hypergeometric_frobenius.py](../../checks/hypergeometric_frobenius.py)

## Related work

- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0072 · Integral solutions of inhomogeneous hypergeometric equations](../../preprints/integral-solutions-of-inhomogeneous-hypergeometric-equations-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
