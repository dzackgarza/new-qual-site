---
schema: qual/card@1
id: P-AZOFF-C08
kind: problem
title: Conformal map of the slit disk $\DD\setminus[0,1)$ onto the disk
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
  note: Checked against Conformal mapping, Problem 8, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Used the square-root branch with 0<Arg z<2pi to unfold the slit disk onto
    the upper half-disk. The map (1+w)/(1-w) sends that half-disk to the first
    quadrant, squaring sends the quadrant to the upper half-plane, and the
    inverse Cayley transform sends the half-plane to the disk. The source
    compilation contains no worked solution.
---

::: {.problem}
Let $D$ be the region obtained by removing the interval $[0, 1)$ from the unit disk $\abs{z} < 1$. Find a conformal map from $D$ onto the open unit disk.
:::

::: {.solution}
Let $D=\DD\sm[0,1)$.
On $\CC\sm[0,\infty)$
take the logarithm branch
$$
\Log z=\log\abs z+i\Arg z,
\qquad
0<\Arg z<2\pi,
$$
and define $s\qty{z}=\exp\!\qty{\frac12\Log z}$.

::: pf

::: {.pf-step #s1}

The map
$$
s:D\longrightarrow
U,
\qquad
U=\theset{w\in\DD:\operatorname{Im}w>0},
$$
is a conformal bijection.

::: pf-proof

For $z\in D$,
$\abs{e^{\frac12\Log z}}=\sqrt{\abs z}<1$
and $0<\arg s\qty{z}=\frac12\Arg z<\pi$.
Thus $s\qty{z}\in U$.

Conversely, if $w\in U$,
then $0<\arg w<\pi$.
Set $z=w^2$.
Then $\abs z<1$ and $0<\arg z<2\pi$,
so $z\in D$. By the chosen branch,
$s\qty{z}=w$.
Thus $s$ is onto, and the identity
$z=s\qty{z}^2$
shows that it is injective.

Since
$s'\qty{z}=\frac{s\qty{z}}{2z}\neq0$
on $D$, the map is conformal.

:::

:::

::: {.pf-step #s2}

The map
$$
\begin{aligned}
M:U&\longrightarrow Q_1,\\
M\qty{w}&=\frac{1+w}{1-w},
\end{aligned}
$$
where $Q_1=\theset{\zeta\in\CC:\operatorname{Re}\zeta>0,\ \operatorname{Im}\zeta>0}$, is a conformal bijection.

::: pf-proof

For $w\in U$,
$\operatorname{Re}M\qty{w}=\frac{1-\abs w^2}{\abs{1-w}^2}>0$
and $\operatorname{Im}M\qty{w}=\frac{2\operatorname{Im}w}{\abs{1-w}^2}>0$.
Hence $M\qty{U}\subseteq Q_1$.

The inverse is
$M^{-1}\qty{\zeta}=\frac{\zeta-1}{\zeta+1}$.
For $\zeta=u+iv\in Q_1$,
$\abs{\zeta+1}^2-\abs{\zeta-1}^2=4u>0$,
so $\abs{\frac{\zeta-1}{\zeta+1}}<1$, and
$\operatorname{Im}M^{-1}\qty{\zeta}=\frac{2v}{\abs{\zeta+1}^2}>0$.
Thus $M^{-1}\qty{Q_1}\subseteq U$, proving bijectivity.

Finally,
$M'\qty{w}=\frac{2}{\qty{1-w}^2}\neq0$
on $U$, so $M$ is conformal.

:::

:::

::: {.pf-step #s3}

The squaring map
$$
\begin{aligned}
P:Q_1&\longrightarrow\mathcal H,\\
P\qty{\zeta}&=\zeta^2,
\end{aligned}
$$
where $\mathcal H=\theset{\xi\in\CC:\operatorname{Im}\xi>0}$, is a conformal bijection.

::: pf-proof

If $\zeta=u+iv\in Q_1$, then
$\operatorname{Im}\qty{\zeta^2}=2uv>0$.
Conversely, each $\xi\in\mathcal H$ has exactly one square root with argument
in $\qty{0,\frac{\pi}{2}}$,
so exactly one square root lies in $Q_1$. Hence $P$ is bijective.

Since
$P'\qty{\zeta}=2\zeta\neq0$
on $Q_1$, it is conformal.

:::

:::

::: {.pf-step #s4}

The Cayley map
$$
\begin{aligned}
C:\mathcal H&\longrightarrow\DD,\\
C\qty{\xi}&=\frac{\xi-i}{\xi+i},
\end{aligned}
$$
is a conformal bijection.

::: pf-proof

For $\xi=x+iy$ with $y>0$,
$\abs{\xi+i}^2-\abs{\xi-i}^2=4y>0$,
so $\abs{\frac{\xi-i}{\xi+i}}<1$. Its inverse is
$C^{-1}\qty{\eta}=i\frac{1+\eta}{1-\eta}$,
which maps $\DD$ into $\mathcal H$. Hence $C$ is bijective. Also
$C'\qty{\xi}=\frac{2i}{\qty{\xi+i}^2}\neq0$
on $\mathcal H$, so it is conformal.

:::

:::

::: {.pf-step}

Put
$q\qty{z}=\qty{\frac{1+e^{\frac12\Log z}}{1-e^{\frac12\Log z}}}^2$.
A conformal bijection from the slit disk $D$ onto the unit disk is
$\boxed{F\qty{z}=\frac{q\qty{z}-i}{q\qty{z}+i},\qquad s\qty{z}=\exp\!\qty{\frac12\Log z},\quad 0<\Arg z<2\pi}$.

::: pf-proof

By steps [](#s1){.pf-ref}, [](#s2){.pf-ref}, [](#s3){.pf-ref} and [](#s4){.pf-ref},
$F=C\circ P\circ M\circ s$
is a composition of conformal bijections
$D\xrightarrow{s}U\xrightarrow{M}Q_1\xrightarrow{P}\mathcal H\xrightarrow{C}\DD$.
Therefore $F$ is a conformal bijection from $D$ onto $\DD$.

:::

:::

:::

:::
