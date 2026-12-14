---
schema: qual/card@1
id: P-XERC4
kind: problem
title: Prime and maximal ideals $\qty{x^2+1}$, $\qty{6,x}$, and $\qty{y^2-x^3}$
classification:
  areas:
  - algebra
  topics:
  - Maximal Ideals
  - Prime Ideals
relations: []
review: draft
audit:
- event: solution-written
  by: muse-spark-1.2
  date: 2026-08-30
---
::: {.problem}
In each item, a commutative ring $R$ and an ideal $I \subseteq R$ are given.
Determine whether $I$ is prime, maximal, both, or neither.

(a) $R = \CC[x]$, $I = (x^2+1)$.

(b) $R = \ZZ[x]$, $I = (6, x)$.

(c) $R = \CC[x,y]$, $I = (y^2 - x^3)$.
:::

::: {.solution}

::: pf

::: {.pf-step}

(a) The ideal $I=\qty{x^2+1}$ is $\boxed{\text{neither prime nor maximal}}$ in
$\CC\polynomialring{x}$.

::: pf-proof

Over $\CC$, $x^2+1=\qty{x-i}\qty{x+i}$.
Neither factor belongs to $\qty{x^2+1}$, since each has smaller degree than
$x^2+1$, but their product does. Hence $\qty{x^2+1}$ is not prime.

Moreover, $\qty{x^2+1}\subsetneq\qty{x-i}\subsetneq\CC\polynomialring{x}$.
The first containment is strict because $x-i\notin\qty{x^2+1}$, and the second
is strict because $\qty{x-i}$ is a proper ideal. Therefore $\qty{x^2+1}$ is not
maximal.

:::

:::

::: {.pf-step}

(b) The ideal $I=\qty{6,x}$ is $\boxed{\text{neither prime nor maximal}}$ in
$\ZZ\polynomialring{x}$.

::: pf-proof

Evaluation at $x=0$ followed by reduction modulo $6$ defines a surjective
homomorphism $\ZZ\polynomialring{x}\longrightarrow\ZZ/6\ZZ$
whose kernel is $\qty{6,x}$. Hence $\ZZ\polynomialring{x}/\qty{6,x}\cong\ZZ/6\ZZ$.
The quotient is not an integral domain because
$\overline2\,\overline3=\overline0$ with
$\overline2,\overline3\ne\overline0$, so $\qty{6,x}$ is not prime. It is
also not a field, so $\qty{6,x}$ is not maximal.

:::

:::

::: {.pf-step}

(c) The ideal $I=\qty{y^2-x^3}$ is $\boxed{\text{prime but not maximal}}$ in
$\CC\polynomialring{x,y}$.

::: pf-proof

Regard $y^2-x^3$ as a polynomial in $y$ over the UFD $\CC\polynomialring{x}$. It is
primitive. Over the fraction field $\CC\functionfield{x}$, a quadratic polynomial
$y^2-x^3$ is reducible only if $x^3$ is a square in $\CC\functionfield{x}$. This is
impossible: the valuation at the irreducible polynomial $x$ of a square is
even, whereas the valuation of $x^3$ is $3$. Thus $y^2-x^3$ is irreducible
in $\CC\functionfield{x}\polynomialring{y}$, and Gauss's lemma implies that it is irreducible in
$\CC\polynomialring{x,y}$.

Since $\CC\polynomialring{x,y}$ is a UFD, every irreducible element is prime. Hence
$\qty{y^2-x^3}$ is a prime ideal.

It is not maximal because
$\qty{y^2-x^3}\subsetneq\qty{x,y}\subsetneq\CC\polynomialring{x,y}$.
Indeed, $y^2-x^3\in\qty{x,y}$, while
$x\notin\qty{y^2-x^3}$: if
$x=\qty{y^2-x^3}g\qty{x,y}$ with $g\ne0$, then the degree in $y$ of the right-hand
side would be at least $2$, whereas the degree in $y$ of $x$ is $0$.
Finally, $\qty{x,y}$ is proper because evaluation at $\qty{0,0}$ has kernel
$\qty{x,y}$.

:::

:::

:::

:::
