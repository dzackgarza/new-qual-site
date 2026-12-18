---
schema: qual/card@1
id: P-AZOFF-C10
kind: problem
title: Conformal map of $\CC\setminus\theset{x\in\RR:x^2\ge1}$ onto the disk
classification:
  areas: [complex-analysis]
  topics:
  - Conformal Maps
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Conformal mapping, Problem 10, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Used M(z)=(1+z)/(1-z) to send the two deleted real rays to the
    nonpositive real slit. The principal square root maps that slit plane
    biholomorphically to the right half-plane, and (w-1)/(w+1) maps the right
    half-plane to the unit disk. The source compilation contains no worked
    solution.
---

::: {.problem}
Find a conformal map from $\CC \backslash \{ x \in \RR : \abs{ x } \geq 1 \}$ onto the open unit disk.
:::

::: {.solution}
Let $D=\CC\sm\theset{x\in\RR:x^2\geq1}$ and define
$M\qty{z}=\frac{1+z}{1-z}$.

::: pf

::: {.pf-step #s1}

The map $M:D\longrightarrow\CC\sm(-\infty,0]$ is a conformal bijection.

::: pf-proof

The only pole of $M$ is $z=1$, which is not in $D$. Its inverse is
$M^{-1}\qty{w}=\frac{w-1}{w+1}$.

On the two deleted rays away from the pole,
$$
(-\infty,-1]
\longmapsto
(-1,0],
\qquad
\qty{1,\infty}
\longmapsto
\qty{-\infty,-1}.
$$
The remaining deleted point $z=1$ is the pole of $M$.
Conversely, if $w\leq0$ is real and $w\neq-1$, then
$M^{-1}\qty{w}\in\RR$ and $\abs{\frac{w-1}{w+1}}\geq1$.
Thus a finite point $z$ lies in $D$ exactly when $M\qty{z}$ does not lie on the
nonpositive real axis. Since $-1$ itself belongs to the deleted target slit,
the inverse is defined at every point of $\CC\sm(-\infty,0]$.
Hence $M$ is bijective between the stated domains.

Finally,
$M'\qty{z}=\frac{2}{\qty{1-z}^2}\neq0$
on $D$, so $M$ is conformal.

:::

:::

::: {.pf-step #s2}

On $\CC\sm(-\infty,0]$ take the principal logarithm
$$
\Log w=\log\abs w+i\Arg w,
\qquad
-\pi<\Arg w<\pi,
$$
and put $s\qty{w}=\exp\!\qty{\frac12\Log w}$.
Then
$$
s:\CC\sm(-\infty,0]\longrightarrow
R,
\qquad
R=\theset{\zeta\in\CC:\operatorname{Re}\zeta>0},
$$
is a conformal bijection.

::: pf-proof

The argument of $s\qty{w}$ is
$\frac12\Arg w\in\qty{-\frac{\pi}{2},\frac{\pi}{2}}$,
so $s\qty{w}\in R$.

Conversely, if $\zeta\in R$, then
$-\frac{\pi}{2}<\arg\zeta<\frac{\pi}{2}$.
Thus $w=\zeta^2$
has argument in $\qty{-\pi,\pi}$ and lies in the slit plane, with
$s\qty{w}=\zeta$.
This proves surjectivity, and $w=s\qty{w}^2$ proves injectivity.

Also
$s'\qty{w}=\frac{s\qty{w}}{2w}\neq0$,
so $s$ is conformal.

:::

:::

::: {.pf-step #s3}

The map
$$
\begin{aligned}
C:R&\longrightarrow\DD,\\
C\qty{\zeta}&=\frac{\zeta-1}{\zeta+1},
\end{aligned}
$$
is a conformal bijection.

::: pf-proof

For $\zeta=u+iv$ with $u>0$,
$\abs{\zeta+1}^2-\abs{\zeta-1}^2=4u>0$,
so $\abs{\frac{\zeta-1}{\zeta+1}}<1$.

Its inverse is
$C^{-1}\qty{\eta}=\frac{1+\eta}{1-\eta}$,
and for $\eta\in\DD$,
$\operatorname{Re}C^{-1}\qty{\eta}=\frac{1-\abs\eta^2}{\abs{1-\eta}^2}>0$.
Hence $C$ is bijective. Since
$C'\qty{\zeta}=\frac{2}{\qty{\zeta+1}^2}\neq0$
on $R$, it is conformal.

:::

:::

::: {.pf-step}

Put
$q\qty{z}=s\qty{\frac{1+z}{1-z}}=\exp\!\bqty{\frac12\Log\frac{1+z}{1-z}}$,
where the logarithm is the principal branch. A conformal bijection from $D$
onto the unit disk is
$\boxed{F\qty{z}=\frac{q\qty{z}-1}{q\qty{z}+1}}$.

::: pf-proof

By steps [](#s1){.pf-ref}, [](#s2){.pf-ref} and [](#s3){.pf-ref},
$F=C\circ s\circ M$
is a composition of conformal bijections
$D\xrightarrow{M}\CC\sm(-\infty,0]
\xrightarrow{s}R\xrightarrow{C}\DD$.
Therefore $F$ is a conformal bijection from $D$ onto $\DD$.

:::

:::

:::

:::
