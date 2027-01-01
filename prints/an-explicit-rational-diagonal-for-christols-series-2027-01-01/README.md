# [An explicit rational diagonal for Christol’s series](paper.pdf)

[Prints](../README.md) · Prepared from [M0081](../../CONTENTS.md#m0081) · 1 January 2027

## Result

The paper gives an explicit rational function over $\mathbb Q$ in three variables, regular at the origin, whose diagonal is Christol’s series ${}_3F_2(1/9,4/9,5/9;1/3,1;t)$. Jordan previously proved [existence and the minimality of three variables](https://hexagonmath.org/2611.00628), without a formula.

Let $\beta,\bar\beta=(3\pm\sqrt{-3})/2$ and $A=(1-m)(1+\beta u)^3+m(1+\bar\beta u)^3$. Theorem 1.1 states that for every rational $\rho$ the coefficient of $t^n$ in ${}_3F_2(\rho-1/3,\rho,1-\rho;1/3,1;27t)$ is the coefficient of $u^{3n}m^nz^n$ in

$$\frac{(1+u)^2A_uA^{-\rho}}{3\beta\left((1+u)^3(1-m)-zA\right)}.$$

A change of variables turns $A$ into a perfect power and gives the rational function as a trace from an algebra of rank six.

## What differs from M0081

- The proof of the coefficient formula is new. A telescoping identity with fifteen coefficients, printed in full, replaces the closed cycle and the trace of a differential form.
- The formula displayed above is new to this edition.
- The rational function, its extension to rational $\rho$ and the change of variables come from M0081, in different notation.

## Verification

The proof needs one polynomial identity, equation (2.7), which the program expands symbolically. The other checks are finite or probabilistic and are not used in the proof. Run from this directory with Python 3.11 or later and assertions enabled.

```sh
python3 -B verify.py
python3 -B verify.py --long
python3 -B verify.py --compare ../../preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/christol.json
```

The first command also tests the coefficient formula for all $\rho$ through index 3, and both formulas at several values of $\rho$ through index 5. The second uses $\rho=4/9$ and reaches index 24 for the coefficient formula and 12 for equation (3.4), which reads the same coefficients from the quotient before the trace. The third compares the trace with the expanded quotient of M0081 at 20 random points modulo $2^{61}-1$.

There is no Lean proof. AI systems generated the mathematics, program and text, with ChatGPT for M0081 and Claude for this edition. Review has been by AI systems only. There has been no independent human peer review and no claim of priority is made. Christol’s conjecture in general remains open in this work.

## Files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Checks](verify.py) · [Attribution and citation](../../PUBLICATION.md)

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
