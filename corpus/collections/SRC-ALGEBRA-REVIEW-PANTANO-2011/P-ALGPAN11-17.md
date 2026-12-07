---
schema: qual/card@1
id: P-ALGPAN11-17
kind: problem
title: Abelian groups of order 16 with exponent dividing 4
classification:
  areas:
  - algebra
  topics:
  - Abelian Groups
  - Structure Theorem
relations: []
review: draft
audit:
- event: solution-written
  by: gpt-5.6-sol
  date: 2026-09-13
- event: solution-reviewed
  by: gpt-5.6-sol
  date: 2026-09-13
  note: Checked against the retained Pantano 2011 algebra-review source scan and verified from the stated algebraic criterion.
- event: source-checked
  by: claude-opus-5
  date: 2026-09-16
  note: Replaced the misattached scan of test 1, problem 46 with a transcription of test 1, problem 49 from ALGEBRA_REVIEW1.pdf page 5.
---
::: {.problem}
Up to isomorphism, how many additive abelian groups $G$ of order $16$ have the property that $x + x + x + x = 0$ for each $x$ in $G$?

(A) $0$ (B) $1$ (C) $2$ (D) $3$ (E) $5$
:::

::: {.solution}

::: pf

::: {.pf-step}

Up to isomorphism there are exactly $\boxed{3}$ abelian groups of order $16$ with $4x=0$ for every element: $C_4\times C_4$, $C_4\times C_2\times C_2$ and $C_2^4$, which is choice (D).

::: pf-proof

An abelian group of order $16=2^4$ is a product of cyclic groups corresponding to a partition of $4$.
The condition $4x=0$ for every $x$ says the exponent divides $4$, so no cyclic factor may have order $8$ or $16$.
Hence all parts of the partition are at most $2$.

The partitions are
$$
2+2,\qquad2+1+1,\qquad1+1+1+1,
$$
giving
$$
C_4\times C_4,
\qquad C_4\times C_2\times C_2,
\qquad C_2^4.
$$
These are pairwise nonisomorphic and exhaust the possibilities.

:::

:::

:::

:::
