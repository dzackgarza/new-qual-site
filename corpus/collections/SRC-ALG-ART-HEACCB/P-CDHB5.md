---
schema: qual/card@1
id: P-CDHB5
kind: problem
title: An abelian group is a $\ZZ$-module in a unique way
classification:
  areas:
  - algebra
  topics:
  - Modules
  - Abelian Groups
relations: []
audit:
- event: solution-written
  by: Codex 5.3 Spark Extra High
  date: 2026-08-30
- event: source-checked
  by: OpenAI
  date: 2026-09-10
- event: solution-reviewed
  by: OpenAI
  date: 2026-09-10
review: draft
---
::: {.problem}
Let $A$ be an abelian group, and show $A$ is a $\ZZ\dash$module in a unique way.
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

There is a $\ZZ$-action on $A$ defined by repeated addition.

::: pf-proof

For $a\in A$ and $n\in\ZZ$, define
$$
n\cdot a=
\begin{cases}
\underbrace{a+\cdots+a}_{n\text{ terms}},&n>0,\\
0,&n=0,\\
-\underbrace{(a+\cdots+a)}_{-n\text{ terms}},&n<0.
\end{cases}
$$

:::

:::

::: {.pf-step #s2}

This action makes $A$ a $\ZZ$-module.

::: pf-proof

For $m,n\in\ZZ$ and $a,b\in A$, repeated addition and the abelian group law give
$$
n\cdot(a+b)=n\cdot a+n\cdot b,
$$
$$
(m+n)\cdot a=m\cdot a+n\cdot a,
$$
and
$$
(mn)\cdot a=m\cdot(n\cdot a).
$$
Also $1\cdot a=a$. Hence all module axioms hold.

:::

:::

::: {.pf-step #s3}

This $\ZZ$-module structure is unique.

::: pf-proof

For every $a\in A$, any $\ZZ$-module structure on $A$ satisfies $1\cdot a=a$ by the module axiom. For $n>0$,
$$
n\cdot a=(\underbrace{1+\cdots+1}_{n\text{ terms}})\cdot a
=\underbrace{a+\cdots+a}_{n\text{ terms}},
$$
for $n=0$ the scalar distributivity law gives
$$
0\cdot a=(0+0)\cdot a=0\cdot a+0\cdot a,
$$
so $0\cdot a=0$ after cancelling in the group, and
$$
(-n)\cdot a=-(n\cdot a)\qquad(n>0).
$$
Thus the scalar action is forced to be exactly the action constructed in step [](#s1){.pf-ref}.

:::

:::

::: {.pf-step}

Therefore every abelian group admits $\boxed{\text{a unique }\ZZ\text{-module structure}}$.

::: pf-proof

Existence is step [](#s2){.pf-ref} and uniqueness is step [](#s3){.pf-ref}.

:::

:::

:::

:::
