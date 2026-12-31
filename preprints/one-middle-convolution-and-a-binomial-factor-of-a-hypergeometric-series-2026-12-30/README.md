# [One middle convolution and a binomial factor of a hypergeometric series](paper.pdf)

[M0059](../../CONTENTS.md#m0059) · Preprint · 30 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

For a reduced nonresonant rational hypergeometric series of height at least two, consider a single additive middle convolution after tensoring with a finite-monodromy system.

The paper proposes an equivalence between reducing the full Hodge width at all conjugates and removing a binomial Hadamard factor with globally bounded remainder. An order-four example of height three fails the resulting finite test.

The obstruction concerns a single convolution with the stated twists. Diagonality of the example and the general case of Christol’s conjecture remain open. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [convolution_walks.py](../../checks/convolution_walks.py)

## Related work

- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)
- [M0048 · Hypergeometric diagonals from the Morris identity and an obstruction to factorization in height three](../../preprints/hypergeometric-diagonals-from-the-morris-identity-and-an-obstruction-to-factorization-in-height-three-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
