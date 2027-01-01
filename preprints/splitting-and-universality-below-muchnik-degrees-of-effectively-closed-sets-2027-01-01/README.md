# [Splitting and universality below Muchnik degrees of effectively closed sets](paper.pdf)

[M0092](../../CONTENTS.md#m0092) · Preprint · 1 January 2027

**Computability and mathematical logic** · These papers study when infinite problems have computable solutions and how algorithms convert solutions of one problem into solutions of another.

## Abstract

The paper proposes a splitting theorem for the Muchnik degrees of nonempty effectively closed problems in Baire space. Each nonzero degree is the join of two strictly smaller nonzero degrees.

When a hyperarithmetic oracle solves the lower problem but avoids the upper problem, the construction embeds distributive lattices with computable operations and a lightface coanalytic preorder above the lower degree, sending a specified greatest element to the upper degree. The paper also gives a separate sufficient condition for dense splitting. The unrestricted dense splitting question remains open in this work.

ChatGPT generated the arguments, manuscript and finite check. The program tests the paired decoder in Lemma 3. Internal AI review only. No independent human peer review, formal verification or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [muchnik_streams.py](../../checks/muchnik_streams.py)

## Related work

- [M0091 · Local universality and index sets of the Medvedev degrees of effectively closed sets](../../preprints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
