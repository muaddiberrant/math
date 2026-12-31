# [Divisor support and hypergeometric diagonals](paper.pdf)

[M0047](../../CONTENTS.md#m0047) · Preprint · 30 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

Divide the coefficients of a Hadamard product of interlacing algebraic hypergeometric series by $n+q$, where the residue of $q$ avoids the parameters. When is the resulting series a rational diagonal?

Using the rational Hodge theorem for CM abelian varieties, the paper proposes an arithmetic criterion equivalent to global boundedness and to diagonality in this family, with an optimal variable count. A separate argument reduces the nonresonant hypergeometric case of Christol’s conjecture to the generalized Hodge conjecture.

The CM theorem is used as an external preprint input. The general support assertion remains conjectural. The paper also formulates an equivalent extension condition for algebraicity of a primitive Hodge class on a fourfold. ChatGPT generated the arguments, manuscripts and checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [primitive.py](../../checks/primitive.py)

## Related work

- [M0048 · Hypergeometric diagonals from the Morris identity and an obstruction to factorization in height three](../../preprints/hypergeometric-diagonals-from-the-morris-identity-and-an-obstruction-to-factorization-in-height-three-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
