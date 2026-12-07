---
schema: qual/card@1
id: P-ALGPAN11-10
kind: problem
title: Order of a group with a subgroup of order 7 and no element of order 2
classification:
  areas:
  - algebra
  topics:
  - Cosets and Lagrange
  - Groups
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
  by: claude-opus-5.5
  date: 2026-10-31
  note: Statement and choices transcribed from the ALGEBRA_REVIEW1.pdf page render; the machine extractions were garbled at this item.
---
::: {.problem}
If the finite group $G$ contains a subgroup of order seven but no element (other than the identity) is its own inverse, then the order of $G$ could be

(A) $27$ (B) $28$ (C) $35$ (D) $37$ (E) $42$
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

If a finite group $G$ has a subgroup of order $7$ and no element of order $2$, then $7\mid\cardinality{G}$ and $\cardinality{G}$ is odd.

::: pf-proof

Since $G$ contains a subgroup of order $7$, Lagrange's theorem gives $7\mid\cardinality{G}$.
Since no nonidentity element is its own inverse, $G$ has no element of order $2$.
By Cauchy's theorem, $\cardinality{G}$ must therefore be odd.

:::

:::

::: {.pf-step #s2}

Among the five choices the only odd multiple of $7$ is $35$, and $C_{35}$ has a subgroup of order $7$ and no element of order $2$.

::: pf-proof

Among $27,28,35,37,42$, the only odd multiple of $7$ is $35$.
This value occurs: the cyclic group $C_{35}$ contains a subgroup of order $7$ and, being of odd order, has no nontrivial element of order $2$.

:::

:::

::: pf-qed

Step [](#s1){.pf-ref} restricts the possible order to an odd multiple of $7$, and step [](#s2){.pf-ref} shows that among the choices exactly $\boxed{35}$ works, which is choice (C).

:::

:::

:::
