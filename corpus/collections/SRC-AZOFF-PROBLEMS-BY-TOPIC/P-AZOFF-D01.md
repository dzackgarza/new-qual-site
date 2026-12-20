---
schema: qual/card@1
id: P-AZOFF-D01
kind: problem
title: Riemann integrability of $g$ when $\abs{g\qty{x}-g\qty{y}}\le\abs{f\qty{x}-f\qty{y}}$
classification:
  areas: [complex-analysis]
  topics:
  - Riemann Integration
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Integrals and Cauchy’s theorem, Problem 1, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Compared Darboux oscillations interval by interval. The hypothesis gives
    osc_I(g)<=osc_I(f) on every subinterval, so every partition whose upper
    and lower sums for f differ by less than epsilon has the same property
    for g. The source compilation contains no worked solution.
---

::: {.problem}
Suppose $f , g : [ 0 , 1 ] \to \RR$ with $f$ Riemann integrable and

$$
\abs{ g ( x ) - g ( y ) } \leq \abs{ f ( x ) - f ( y ) } , \qquad x , y \in [ 0 , 1 ] .
$$

Prove that $g$ is also Riemann integrable.
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

The function $g$ is bounded on $\intvl{0,1}$.

::: pf-proof

Since $f$ is Riemann integrable, it is bounded, so there is $M\geq0$ such that
$\abs{f\qty{x}}\leq M$ for every $x\in\intvl{0,1}$.

Fix $y_0\in\intvl{0,1}$. For every $x\in\intvl{0,1}$,
$$
\begin{aligned}
\abs{g\qty{x}}&\leq\abs{g\qty{y_0}}+\abs{g\qty{x}-g\qty{y_0}}\\
&\leq\abs{g\qty{y_0}}+\abs{f\qty{x}-f\qty{y_0}}\\
&\leq\abs{g\qty{y_0}}+2M.
\end{aligned}
$$
Hence $g$ is bounded.

:::

:::

::: {.pf-step #s2}

For every nonempty interval $I\subseteq\intvl{0,1}$, the oscillations satisfy
$\operatorname{osc}_I\qty{g}\leq\operatorname{osc}_I\qty{f}$, where
$\operatorname{osc}_I\qty{h}=\sup_I h-\inf_I h$.

::: pf-proof

For all $x,y\in I$, the hypothesis gives
$\abs{g\qty{x}-g\qty{y}}\leq\abs{f\qty{x}-f\qty{y}}\leq\sup_I f-\inf_I f$.
Taking the supremum over $x,y\in I$ on the left gives
$\sup_I g-\inf_I g\leq\sup_I f-\inf_I f$.

:::

:::

::: {.pf-step #s3}

For every partition $P:\quad 0=x_0<x_1<\cdots<x_n=1$, one has
$U\qty{g,P}-L\qty{g,P}\leq U\qty{f,P}-L\qty{f,P}$.

::: pf-proof

Let $I_j=\intvl{x_{j-1},x_j}$.
By the definitions of the upper and lower Darboux sums,
$U\qty{h,P}-L\qty{h,P}=\sum_{j=1}^n\operatorname{osc}_{I_j}\qty{h}\qty{x_j-x_{j-1}}$
for any bounded real-valued function $h$. Applying step [](#s2){.pf-ref} to each
$I_j$ gives the stated inequality.

:::

:::

::: {.pf-step #s4}

For every $\varepsilon>0$, there is a partition $P$ such that
$U\qty{g,P}-L\qty{g,P}<\varepsilon$.

::: pf-proof

Since $f$ is Riemann integrable, the Darboux criterion gives a partition $P$
with $U\qty{f,P}-L\qty{f,P}<\varepsilon$.
Step [](#s3){.pf-ref} then gives
$U\qty{g,P}-L\qty{g,P}\leq U\qty{f,P}-L\qty{f,P}<\varepsilon$.

:::

:::

::: {.pf-step}

The function $g$ is Riemann integrable on $\intvl{0,1}$.

::: pf-proof

Step [](#s1){.pf-ref} gives boundedness, and step [](#s4){.pf-ref} verifies the Darboux criterion for
Riemann integrability.

:::

:::

:::

:::
