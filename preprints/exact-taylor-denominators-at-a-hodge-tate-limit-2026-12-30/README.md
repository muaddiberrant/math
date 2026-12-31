# [Exact Taylor denominators at a Hodge–Tate limit](paper.pdf)

[M0070](../../CONTENTS.md#m0070) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

This standalone note strengthens the split Tate criterion of M0069. It assumes diagonal Hodge types on the graded limit of the ambient geometric tensor. It needs neither the tensor estimate of M0064 nor a motivated splitting of the limit.

For a fixed algebraic initial vector of depth $k$ in a simple system with largest logarithm exponent $n$, the proposed maximum vector coefficient norm below degree $p^s$ is $p^{(s-1)(n-k)/2}$ for every $s$ at all sufficiently large places. The proof gives a Frobenius recursion, eventual periodicity of norm increments and a test for scalar growth after finite cover.

The rank-four companion in M0059 has different growth exponents in two prime classes, excluding a realization of its full system under the stated Hodge–Tate hypothesis at zero. Other surface realizations remain possible. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [tate_jets.py](../../checks/tate_jets.py)

## Related work

- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)
- [M0065 · Taylor denominators for Gauss–Manin connections with a fibre of abelian type](../../preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
