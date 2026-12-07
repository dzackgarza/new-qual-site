---
schema: qual/card@1
id: P-ALGREV1-06
kind: problem
title: The additive quotient by the center is not cyclic
classification:
  areas:
  - algebra
  topics:
  - Center of a Ring
  - Cyclic Groups
relations: []
review: draft
audit:
- event: source-checked
  by: chatgpt
  date: 2026-09-11
  note: "Compared the card with Review1.md, open-ended question 6."
- event: solution-written
  by: chatgpt
  date: 2026-09-11
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-11
  note: "Showed a cyclic additive quotient would force every two ring elements to commute modulo central corrections, contradicting noncommutativity."
---
::: {.problem}
Let $R$ be a noncommutative ring and let $Z(R)$ be its center. Prove that the additive group of $R/Z(R)$ is not cyclic.
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

If the additive group $R/Z(R)$ is cyclic, then it has the form $\langle a+Z(R)\rangle$ for some $a\in R$.

::: pf-proof

There is some $a\in R$ such that
$$
R/Z(R)=\langle a+Z(R)\rangle.
$$
Thus for every $x\in R$ there are an integer $m$ and an element
$z\in Z(R)$ such that
$$
x=ma+z.
$$

:::

:::

::: {.pf-step #s2}

Any two elements of $R$ then commute.

::: pf-proof

Take arbitrary $x,y\in R$. By step [](#s1){.pf-ref} write
$$
x=ma+z,
\qquad
y=na+w,
$$
with $m,n\in\ZZ$ and $z,w\in Z(R)$. Since $z$ and $w$ commute with
every element of $R$,
$$
\begin{aligned}
xy
&=(ma+z)(na+w)\\
&=mn a^2+maw+nza+zw,
\end{aligned}
$$
while
$$
\begin{aligned}
yx
&=(na+w)(ma+z)\\
&=mn a^2+naz+mwa+wz.
\end{aligned}
$$
Using $aw=wa$, $za=az$, and $zw=wz$, the two expressions are equal.
Hence $xy=yx$.

:::

:::

::: pf-step

$\boxed{(R/Z(R),+)\text{ is not cyclic}}$.

::: pf-proof

Suppose that $R/Z(R)$ were cyclic. Step [](#s2){.pf-ref} then shows that every pair of
elements of $R$ commutes, so $R$ would be commutative, contradicting the hypothesis.

:::

:::


:::

:::
