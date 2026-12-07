---
schema: qual/card@1
id: P-ALGREV1-07
kind: problem
title: Classify abelian groups of order 200
classification:
  areas:
  - algebra
  topics:
  - Abelian Groups
  - Structure Theorem
relations: []
review: draft
audit:
- event: source-checked
  by: chatgpt
  date: 2026-09-11
  note: "Compared the card with Review1.md, open-ended question 7."
- event: solution-written
  by: chatgpt
  date: 2026-09-11
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-11
  note: "Applied the finite abelian group classification to the 2-primary and 5-primary parts and obtained six pairwise nonisomorphic groups."
---
::: {.problem}
Find all abelian groups of order $200$, up to isomorphism.
:::

::: {.solution}
Since
$$
200=2^3\cdot5^2,
$$
the classification theorem for finite abelian groups separates the problem
into the $2$-primary and $5$-primary parts.

::: pf

::: {.pf-step #s1}

Up to isomorphism there are exactly three abelian groups of order $2^3$, one for each partition of $3$.

::: pf-proof

The partitions of $3$ are
$$
3,\qquad 2+1,\qquad 1+1+1.
$$
Therefore the three possibilities are
$$
\ZZ_8,
\qquad
\ZZ_4\times\ZZ_2,
\qquad
\ZZ_2\times\ZZ_2\times\ZZ_2.
$$

:::

:::

::: {.pf-step #s2}

Up to isomorphism there are exactly two abelian groups of order $5^2$, one for each partition of $2$.

::: pf-proof

The partitions of $2$ are
$$
2,\qquad1+1.
$$
Hence the two possibilities are
$$
\ZZ_{25},
\qquad
\ZZ_5\times\ZZ_5.
$$

:::

:::

::: pf-step

The abelian groups of order $200$ are exactly
$$
\boxed{
\begin{aligned}
&\ZZ_8\times\ZZ_{25},\\
&\ZZ_8\times\ZZ_5\times\ZZ_5,\\
&\ZZ_4\times\ZZ_2\times\ZZ_{25},\\
&\ZZ_4\times\ZZ_2\times\ZZ_5\times\ZZ_5,\\
&\ZZ_2\times\ZZ_2\times\ZZ_2\times\ZZ_{25},\\
&\ZZ_2\times\ZZ_2\times\ZZ_2\times\ZZ_5\times\ZZ_5.
\end{aligned}}
$$

::: pf-proof

Every finite abelian group of order $200$ is the internal direct product of its Sylow
$2$-subgroup and its Sylow $5$-subgroup, and those are groups from step [](#s1){.pf-ref} and
step [](#s2){.pf-ref} respectively, so it is isomorphic to exactly one product of a group
from each step. That gives $3\cdot2=6$ isomorphism types, and no two of them are isomorphic.

:::

:::

:::

:::
