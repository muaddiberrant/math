# [Algebraic series as Laurent constant terms](paper.pdf)

[M0094](../../CONTENTS.md#m0094) · Preprint · 1 January 2027

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The paper gives a finite test for the coefficients of an algebraic series over $\mathbb Q$ to be constant terms of $QP^n$ for Laurent polynomials $P,Q$ over $\mathbb Q$. This addresses [Question 1.7 of Bostan, Straub and Yurkevich](https://arxiv.org/pdf/2212.10116v3#page=5).

For a finite sum the proposed minimum is the number of finite poles of the rational average plus the dimension of an inertia-fixed space. Two variables suffice per term. For balanced integral factorial ratios of height one the possibilities are precisely binomial and super Catalan ratios. The sequence $(8n)!n!/((4n)!(3n)!(2n)!)$ in [Yurkevich’s Question 10.46](https://homepage.univie.ac.at/herwig.hauser/Publications/yurkevich%20dissertation%202023.pdf#page=187) is excluded even from finite sums. The proof uses invariant cycles, interpolation of principal parts and simply laced root systems.

The general hypergeometric question and Christol’s conjecture remain open here. ChatGPT generated the arguments, paper and separate finite calculation. Internal AI review only. No independent human peer review, formal verification or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [algebraic_ct.py](../../checks/algebraic_ct.py)

## Related work

- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0087 · Blocks and sections of $P$-recursive sequences modulo prime powers](../../preprints/blocks-and-sections-of-p-recursive-sequences-modulo-prime-powers-2027-01-01/README.md)
- [M0081 · An explicit three-variable rational diagonal for Christol's ninths](../../preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
