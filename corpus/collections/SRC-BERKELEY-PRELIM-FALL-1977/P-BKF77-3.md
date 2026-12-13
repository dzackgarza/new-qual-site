---
schema: qual/card@1
id: P-BKF77-3
kind: problem
title: Matrix powers converge to zero exactly below the spectral radius threshold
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
  note: "Proved necessity on eigenvectors and sufficiency blockwise from the binomial formula for powers of Jordan blocks."
---
::: {.problem}
Let $T$ be an $n\times n$ complex matrix. Show that
$$
\lim_{k\to\infty}T^k=0
$$
if and only if every eigenvalue of $T$ has absolute value less than $1$.
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

If $T^k\to0$, then every eigenvalue of $T$ has absolute value less than $1$.

::: pf-proof

Let $\lambda$ be an eigenvalue of $T$ with nonzero eigenvector $v$, so $Tv=\lambda v$ and hence $T^kv=\lambda^kv$ for every $k\ge0$. Since $T^k\to0$, we have $T^kv\to0$, hence $\lambda^kv\to0$. Because $v\ne0$, this forces $\abs{\lambda}^k\to0$, which is possible only when $\abs{\lambda}<1$.

:::

:::

::: {.pf-step #s2}

If $T=SJS^{-1}$ with $J$ block diagonal and every diagonal block of $J$ has powers tending to zero, then $T^k\to0$.

::: pf-proof

Let $J_1,\ldots,J_m$ be the diagonal blocks of $J$. Then $J^k$ is block diagonal with diagonal blocks $J_1^k,\ldots,J_m^k$, and a matrix sequence converges exactly when each of its entries does, so $J^k\to0$. Since $T^k=SJ^kS^{-1}$ and conjugation by the fixed invertible $S$ is continuous, $T^k\to0$.

:::

:::

::: {.pf-step #s3}

Powers of a Jordan block with $\abs{\lambda}<1$ tend to zero.

::: pf-proof

Let $J_\lambda=\lambda I+N$ be a Jordan block of size $r$, where $N^r=0$. Since $\lambda I$ and $N$ commute, the binomial theorem gives $J_\lambda^k=\sum_{j=0}^{r-1}\binom{k}{j}\lambda^{k-j}N^j$.

If $\lambda=0$, then $J_0^k=N^k=0$ for all $k\ge r$.

Now suppose $0<\abs{\lambda}<1$. For each fixed $j<r$, $\binom{k}{j}\abs{\lambda}^{k-j}\le\frac{k^j}{j!}\abs{\lambda}^{k-j}$, and an exponential with ratio strictly less than $1$ dominates every fixed polynomial, so $k^j\abs{\lambda}^k\to0$. Hence $\binom{k}{j}\lambda^{k-j}\to0$ for every $j=0,\ldots,r-1$, and since $\sum_{j=0}^{r-1}\binom{k}{j}\lambda^{k-j}N^j$ has only finitely many terms, $J_\lambda^k\to0$.

:::

:::

::: pf-step

$\boxed{T^k\to0 \iff \text{every eigenvalue } \lambda \text{ of } T \text{ satisfies } \abs{\lambda}<1}$.

::: pf-proof

For the converse, assume every eigenvalue of $T$ has absolute value less than $1$. Over $\CC$ write $T=SJS^{-1}$ with $J$ the Jordan normal form of $T$, block diagonal with diagonal blocks the Jordan blocks $J_\lambda$. Each such $\lambda$ is an eigenvalue of $T$, so $\abs{\lambda}<1$ and $J_\lambda^k\to0$ by step [](#s3){.pf-ref}; hence $T^k\to0$ by step [](#s2){.pf-ref}. Step [](#s1){.pf-ref} is the forward implication.

:::

:::

:::

:::
