---
schema: qual/card@1
id: P-AGXMISCGENUSONERAM
kind: problem
title: Maps of finite degree between genus one curves are unramified
classification:
  areas:
  - algebraic-geometry
  topics:
  - Riemann--Hurwitz
  - Ramification
  - Elliptic Curves
relations: []
review: draft
---
::: {.problem}
What is the maximum number of ramification points that a mapping of finite degree from one smooth projective curve over $\CC$ of genus 1 to another smooth projective curve of genus 1 can have?
Give an explanation for your answer.
:::

::: {.solution}

Let $f\colon C\to D$ be a map of finite degree $d$ between smooth projective curves over $\CC$ of genus $1$, with ramification index $e_p$ at $p\in C$.

::: pf

::: {.pf-step #s1}

The total ramification of the map is zero.

::: pf-proof

The [[T-LKT0U|Riemann--Hurwitz formula]] [@Har77, Corollary IV.2.4] gives
$2g(C)-2=d(2g(D)-2)+\sum_{p\in C}(e_p-1)$. Since both genera are $1$,
$0=\sum_{p\in C}(e_p-1)$. Each summand $e_p-1$ is nonnegative, so every
summand is zero.

:::

:::

::: pf-step

The maximum number of ramification points is $\boxed{0}$.

::: pf-proof

By step [](#s1){.pf-ref}, $e_p=1$ for every $p\in C$. Thus $f$ is unramified and has no ramification points.

:::

:::

:::

:::
