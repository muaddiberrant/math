# [Minimal rational diagonals for symmetric powers and the four-puncture recurrence](paper.pdf)

[M0045](../../CONTENTS.md#m0045) · Preprint · 30 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

Consider an order-$r$ regular singular equation whose connected algebraic monodromy acts as the $(r-1)$st symmetric power of the standard representation of $\mathrm{SL}_2$, with nonidentity unipotent local monodromy at zero.

For a nonzero holomorphic solution with this minimal equation the paper relates geometric origin to rational diagonality and obtains an optimal presentation in $r+1$ variables. It gives an algebraic test and explicit formulas for powers in the nondegenerate four-puncture recurrence.

The proof uses weight-one realization and the expansion of periods at a node. The implication from global boundedness alone to geometric origin remains open here. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [four_punctures.py](../../checks/four_punctures.py)

## Related work

- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0040 · Frobenius shifts and dyadic rigidity in an Apéry-like recurrence](../../preprints/frobenius-shifts-and-dyadic-rigidity-in-an-apery-like-recurrence-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
