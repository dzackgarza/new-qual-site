---
schema: qual/card@1
id: P-ALGPAN11-05
kind: problem
title: Proper subgroup of the integers containing three of $p$, $p+q$, $pq$, $p^q$, $q^p$
classification:
  areas:
  - algebra
  topics:
  - Abelian Groups
  - Subgroups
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
Let $p$ and $q$ be distinct primes.
There is a proper subgroup $J$ of the additive group of integers which contains exactly three elements of the set $\{p,\ p+q,\ pq,\ p^q,\ q^p\}$.
Which three elements are in $J$?

(A) $pq,\ p^q,\ q^p$

(B) $p+q,\ pq,\ p^q$

(C) $p,\ p+q,\ pq$

(D) $p,\ p^q,\ q^p$

(E) $p,\ pq,\ p^q$
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

$p\ZZ$ is a proper subgroup of $\ZZ$ containing $p$, $pq$ and $p^q$.

::: pf-proof

Take
$$
J=p\ZZ.
$$
It is proper because $p$ is prime, and $p$, $pq$ and $p^q$ are multiples of $p$.

:::

:::

::: {.pf-step #s2}

Neither $p+q$ nor $q^p$ lies in $p\ZZ$.

::: pf-proof

Because $p$ and $q$ are distinct primes, $p\nmid q$, hence $p\nmid q^p$.
Also
$$
p\mid(p+q)\iff p\mid q,
$$
which is false.

:::

:::

::: pf-step

Therefore the elements of $\{p,p+q,pq,p^q,q^p\}$ that lie in $p\ZZ$ are exactly
$$
\boxed{p,\ pq,\ p^q},
$$
which is choice (E).

::: pf-proof

Step [](#s1){.pf-ref} places $p$, $pq$ and $p^q$ in $p\ZZ$, and step [](#s2){.pf-ref} excludes the other two.

:::

:::

:::

:::
