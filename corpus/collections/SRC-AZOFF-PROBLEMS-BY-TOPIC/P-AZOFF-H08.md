---
schema: qual/card@1
id: P-AZOFF-H08
kind: problem
title: Zeros of the exponential partial sums $P_n$ and $P_n-1$ in a disk
classification:
  areas: [complex-analysis]
  topics:
  - Rouché
  - Zeros
  - Uniform Convergence
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Rouché’s theorem, Problem 8, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: source-checked
  by: claude-opus-5
  date: 2026-09-16
  note: Repaired the OCR-garbled radius to |z| < 10 and cleaned the LaTeX against Rouché’s theorem, Problem 8, of Azoff Problems by Topic.pdf (pdftotext layer reads |z| < 10).
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Used uniform convergence of the exponential partial sums on |z|<=10.
    Rouché against exp(z) gives no zeros of P_n for all sufficiently large
    n. Rouché against exp(z)-1 gives the same zero count as its three zeros
    0 and +/-2pi i inside |z|<10.
- event: solution-written
  by: OpenMath OS (deepseek-v4.1-flash)
  date: 2026-12-12
  note: >-
    The problem asks for three zeros of P_n - 1 in |z| < 10 with no
    multiplicity qualifier, and the proof reached only the count of step 6,
    which is with multiplicity. The zeros are now shown simple for
    n >= N_1 + 1: differentiating the finite sum gives
    (P_n - 1)' = P_{n-1}, and step 3 makes P_{n-1} zero-free in |z| < 10 once
    n - 1 >= N_1. The bound of the last step is now max{2, N_1 + 1, N_2},
    under which the three zeros are distinct. The statement is unchanged; the
    gap and its repair are recorded in COMPLAINTS.md under QUAL-05. No
    certificate covers this card, so the correction is recorded as a rewrite of
    the solution rather than as a `solution-corrected` event.
---

::: {.problem}
For each integer $n \ge 1$, let $P_n(z) = 1 + z + \frac{1}{2!}z^2 + \frac{1}{3!}z^3 + \cdots + \frac{1}{n!}z^n$. Show that for all sufficiently large $n$, the polynomial $P_n$ has no zeros in $\abs{z} < 10$, while the polynomial $P_n(z) - 1$ has exactly 3 zeros there.
:::

::: {.solution}

For $P_n(z)=\sum_{k=0}^{n}\frac{z^k}{k!}$, write the exponential tail as
$R_n(z)=e^z-P_n(z)=\sum_{k=n+1}^{\infty}\frac{z^k}{k!}$.

::: pf

::: {.pf-step #s1}

One has $\sup_{\abs{z}\leq10}\abs{R_n(z)}\longrightarrow0$ as $n\to\infty$.

::: pf-proof

For $\abs{z}\leq10$, $\abs{R_n(z)}\leq\sum_{k=n+1}^{\infty}\frac{10^k}{k!}$.  The numerical series
$\sum_{k=0}^{\infty}\frac{10^k}{k!}=e^{10}$ converges, so its tails tend to zero.  The bound is
independent of $z$.

:::

:::

::: {.pf-step #s2}

On the circle $\abs{z}=10$, $\abs{e^z}\geq e^{-10}$.

::: pf-proof

If $\abs{z}=10$, then $\operatorname{Re}z\geq-10$.  Therefore
$\abs{e^z}=e^{\operatorname{Re}z}\geq e^{-10}$.

:::

:::

::: {.pf-step #s3}

For all sufficiently large $n$, the polynomial $P_n$ has no zeros in $\abs{z}<10$.

::: pf-proof

By step [](#s1){.pf-ref}, choose $N_1$ such that for every $n\geq N_1$,
$\sup_{\abs{z}\leq10}\abs{R_n(z)}<e^{-10}$.  Then on $\abs{z}=10$, steps [](#s1){.pf-ref} and
[](#s2){.pf-ref} give $\abs{P_n(z)-e^z}=\abs{R_n(z)}<\abs{e^z}$.  Rouché's theorem implies that $P_n$
and $e^z$ have the same number of zeros in $\abs{z}<10$.  The exponential has no zeros, so $P_n$ has
none.

:::

:::

::: {.pf-step #s4}

The zeros of $e^z-1$ in $\abs{z}<10$ are exactly $0$, $2\pi i$ and $-2\pi i$, and each is simple.

::: pf-proof

The equation $e^z=1$ has precisely the solutions $z=2\pi i k$ with $k\in\ZZ$.  The condition
$\abs{2\pi k}<10$ holds exactly for $k=0,\pm1$, since $2\pi<10<4\pi$.  Moreover
$\frac{d}{dz}(e^z-1)=e^z$, which equals $1$ at every zero, so all three are simple.

:::

:::

::: {.pf-step #s5}

There is a number $m>0$ such that $\abs{e^z-1}\geq m$ for every $z$ with $\abs{z}=10$.

::: pf-proof

By step [](#s4){.pf-ref}, none of the zeros of $e^z-1$ lies on the circle $\abs{z}=10$.  Thus the
continuous positive function $z\longmapsto\abs{e^z-1}$ has a strictly positive minimum $m$ on that
compact circle.

:::

:::

::: {.pf-step #s6}

For all sufficiently large $n$, the polynomial $P_n-1$ has exactly three zeros in $\abs{z}<10$,
counting multiplicity.

::: pf-proof

By step [](#s1){.pf-ref}, choose $N_2$ such that for every $n\geq N_2$,
$\sup_{\abs{z}\leq10}\abs{R_n(z)}<m$, where $m$ is from step [](#s5){.pf-ref}.  On $\abs{z}=10$,
$$
\begin{aligned}
\abs{(P_n(z)-1)-(e^z-1)}
&=
\abs{P_n(z)-e^z}\\
&=
\abs{R_n(z)}\\
&<
\abs{e^z-1}.
\end{aligned}
$$
Rouché's theorem implies that $P_n-1$ and $e^z-1$ have the same number of zeros in the disk.  Step
[](#s4){.pf-ref} shows that this number is three.

:::

:::

::: {.pf-step #s7}

For every $n\geq N_1+1$, every zero of $P_n-1$ in $\abs{z}<10$ is simple.

::: pf-proof

For $n\geq2$, differentiating the finite sum term by term gives
$\frac{d}{dz}\bigl(P_n(z)-1\bigr)=P_{n-1}(z)$. If also $n-1\geq N_1$, step [](#s3){.pf-ref} gives
that $P_{n-1}$ has no zeros in $\abs{z}<10$, so at every zero of $P_n-1$ in that disk the derivative
$P_{n-1}$ is nonzero and the zero is simple.

:::

:::

::: pf-step

For every $n\geq\max\{2,N_1+1,N_2\}$, $P_n$ has no zeros in $\abs{z}<10$, while $P_n-1$ has exactly
$\boxed{3}$ zeros there, and they are distinct.

::: pf-proof

Step [](#s3){.pf-ref} gives the absence of zeros of $P_n$ for $n\geq N_1$, and $N_1+1>N_1$. Step
[](#s6){.pf-ref} gives exactly three zeros of $P_n-1$ in the disk, counted with multiplicity, for
$n\geq N_2$; step [](#s7){.pf-ref} makes each of them simple once $n\geq N_1+1$, so the polynomial has
three distinct zeros there.

:::

:::

:::

:::

::: {.remark title="Variations"}
The radius $10$ plays no role in the first claim: for every $R>0$ there is $N_R$ such that $P_n$ has no zeros in $\abs z\le R$ for $n>N_R$. The same proof applies with $10$ replaced by $R$, because $P_n\to e^z$ uniformly on $\abs z\le R$ and $\abs{e^z}\geq e^{-R}$ there.
:::
