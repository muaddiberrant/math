# [Hypergeometric diagonals from the Morris identity and an obstruction to factorization in height three](paper.pdf)

[M0048](../../CONTENTS.md#m0048) · Preprint · 30 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The Morris constant term identity gives a family of hypergeometric series in every positive height $h$.

The paper constructs algebraic diagonals in $h$ variables and obtains the optimal rational count $h+1$. In height three and for every sufficiently large parameter denominator, it rules out factorizations into lower positive heights by globally bounded hypergeometric sequences with rational parameters on any arithmetic progression.

These two results do not use Okechukwu’s progression theorem. The further conclusion of infinite Hadamard grade uses that theorem as a preprint input. The general case of Christol’s conjecture remains open. ChatGPT generated the arguments, manuscripts and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [morris.py](../../checks/morris.py)

## Related work

- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
