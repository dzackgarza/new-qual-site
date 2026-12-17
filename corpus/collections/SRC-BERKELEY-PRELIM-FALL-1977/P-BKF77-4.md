---
schema: qual/card@1
id: P-BKF77-4
kind: problem
title: Finite-order invertible operator over a finite field
classification:
  areas:
  - prelim
  topics:
  - Linear Algebra
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-11
- event: solution-written
  by: chatgpt
  date: 2026-09-11
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-11
  note: "Used finiteness of GL(V) over a finite field to force a repetition among positive powers of the invertible operator."
---
::: {.problem}
Let $P$ be a linear operator on a finite-dimensional vector space over a finite field. Show that if $P$ is invertible, then $P^n=I$ for some positive integer $n$.
:::

::: {.solution}

Assume $P$ is invertible. Let the underlying field have $q$ elements and let $d=\dim V$. Then $V$ has exactly $q^d$ elements, so in particular there are only finitely many functions $V\to V$, and hence only finitely many invertible linear operators on $V$, which form the finite group $\GL(V)$.

::: pf

::: {.pf-step #s1}

The powers of $P$ lie in the finite group $\GL(V)$.

::: pf-proof

Because $P$ is invertible, every power $P^k$ with $k\ge0$ is an invertible linear operator, hence an element of $\GL(V)$.

:::

:::

::: {.pf-step #s2}

There are integers $0\le i<j$ with $P^i=P^j$.

::: pf-proof

The infinite sequence $I,P,P^2,P^3,\ldots$ takes values in the finite set $\GL(V)$ of step [](#s1){.pf-ref}, so two of its terms coincide.

:::

:::

::: pf-step

There is a positive integer $n$ with $\boxed{P^n=I}$.

::: pf-proof

By step [](#s2){.pf-ref} there are integers $0\le i<j$ with $P^i=P^j$. Multiplying on the left by $P^{-i}$ gives $I=P^{j-i}$, and $n=j-i$ is a positive integer with $P^n=I$.

:::

:::

:::

:::
