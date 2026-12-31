# M0044 · Short extracts

[Consolidated manuscript](../paper.pdf) · [Record and earlier edition](../README.md) · [Checks](../../../checks/README.md#lattice-green-functions-and-special-values)

These independently readable selections were prepared for revision 1. The corresponding results are unchanged in revision 2. Each extract uses local section and theorem numbers.

| Extract | In the full paper | Scope |
| --- | --- | --- |
| [Lattice Green functions and degree growth modulo primes](series/paper.pdf) · [LaTeX](series/build/main.tex) | [Sections 10–11](../paper.pdf#page=17) | One Taylor center, normalized return series, the Apéry series and degree growth for sums modulo primes. The translated families require the full paper. |
| [Values and derivatives of five lattice Green functions and the Apéry series](values/paper.pdf) · [LaTeX](values/build/main.tex) | [Sections 12–15](../paper.pdf#page=23) | Individual value and derivative pairs follow from Chudnovsky’s theorem. The joint result in Section 4 of the extract uses the additional period hypothesis of Section 15 of the full paper. |

Build either PDF from this directory with TeX Live and Latin Modern.

~~~sh
(cd series/build && latexmk -pdf -halt-on-error main.tex)
(cd values/build && latexmk -pdf -halt-on-error main.tex)
~~~
