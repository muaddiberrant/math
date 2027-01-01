# [Logarithms at the origin and the number of variables of a rational diagonal](paper.pdf)

[Prints](../README.md) · Prepared from [M0044](../../CONTENTS.md#m0044) · 1 January 2027

## Result

Let $f$ be the diagonal of a rational function, and suppose that $f$ is not rational. Theorem 1.1 states that the least number of variables of a rational function with diagonal $f$ is $n+2$, where $n$ is the largest exponent of a logarithm at the origin among the solutions of the minimal differential equation of $f$. For algebraic power series the least number is $n+1$.

Corollary 1.2 follows. If the minimal equation of a diagonal has finite local monodromy at the origin, the diagonal is algebraic.

## Credit

Hassani, Maillard and Zenine [conjectured the formula](https://doi.org/10.1088/1751-8121/adde02) for equations homomorphic to their adjoint. Harder and Kramer-Miller [proved the lower bound](https://doi.org/10.1093/imrn/rnag040). Christol showed that solutions of minimal monodromy weight are diagonals. The upper bound here builds on that idea. A literature search on 1 January 2027 found no earlier proof of the upper bound.

## What differs from M0044

- M0044 called its main theorem proposed and sketched two steps. Both are written out here.
- Semistable reduction with a horizontal boundary is Proposition 3.1.
- The restriction to a local Milnor fibre is replaced by an explicit residue in Lemma 3.2. Proposition 3.3 on the span of the local tori has a new proof from the double complex of Steenbrink, Zucker and El Zein. It replaces the induction that lifted classes in two filtrations at once.
- Lemma 4.3 proves that the cycle of the diagonal has the lowest limit weight by following it through the semistable model.
- The bound at all other singular points is stated as Corollary 1.3.
- The separation theorem, the lattice Green functions, the values and the conditional Section 15 of M0044 are not included.

## Verification

```sh
python3 -B verify.py
```

The program needs Python 3.11 or later, with assertions enabled, and only the standard library. It checks the explicit examples of Section 5 for small indices and illustrates the toric coordinates of Lemma 4.3 in dimension two. It does not check the theorem, its corollaries, the Hodge theory or the minimality of the number of variables. No proof depends on it.

The proof uses published results on limits of mixed Hodge structures, resolution and semistable reduction as inputs. There is no Lean proof. AI systems generated the mathematics, program and text, with ChatGPT for M0044 and Claude for this edition. Review has been by AI systems only. One AI referee, given only the draft, reported no serious error, and its requests for detail and references are incorporated. There has been no independent human peer review and no claim of priority is made. Christol’s conjecture remains open in this work.

## Files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Checks](verify.py) · [Attribution and citation](../../PUBLICATION.md)

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
