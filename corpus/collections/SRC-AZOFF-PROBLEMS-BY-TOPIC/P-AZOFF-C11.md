---
schema: qual/card@1
id: P-AZOFF-C11
kind: problem
title: Conformal map of a slit lens onto the upper half-plane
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
  note: Checked against Conformal mapping, Problem 11, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Used M(z)=(z-i)/(z+i) to send the lens to the wedge
    3pi/4<arg w<5pi/4; the removed segment [0,i) maps to [-1,0). The fourth
    power maps the wedge biholomorphically to the plane slit along the
    nonpositive real axis and maps the removed segment to (0,1], leaving the
    slit plane C minus (-infinity,1]. Translating by -1 and taking the
    principal square root gives the right half-plane, then multiplication by
    i gives the upper half-plane. The source compilation contains no worked
    solution.
---

::: {.problem}
Find a bijective conformal map from
$$
G := \{ z \in \CC : \abs{z - 1} < \sqrt{2},\ \abs{z + 1} < \sqrt{2} \} \setminus [0, i)
$$
onto the open upper half plane.
:::

::: {.solution}
Let $L$ be the unslit lens, the set of $z\in\CC$ with $\abs{z-1}<\sqrt2$ and
$\abs{z+1}<\sqrt2$, and define $M\qty{z}=\frac{z-i}{z+i}$.
Also put $W=\theset{w\in\CC:3\pi/4<\arg w<5\pi/4}$, where the argument on $W$
is chosen in that interval.

::: pf

::: {.pf-step #s1}

The map $M:L\longrightarrow W$ is a conformal bijection.

::: pf-proof

Write $z=x+iy$ and $M\qty{z}=u+iv$.
Since $\abs{z+i}^2=x^2+\qty{y+1}^2$, direct calculation gives
$$
u=\frac{\abs z^2-1}{\abs{z+i}^2},
\qquad
v=\frac{-2x}{\abs{z+i}^2}.
$$
Therefore
$$
\begin{aligned}
u+v&=\frac{\abs z^2-1-2x}{\abs{z+i}^2}=\frac{\abs{z-1}^2-2}{\abs{z+i}^2},\\
u-v&=\frac{\abs z^2-1+2x}{\abs{z+i}^2}=\frac{\abs{z+1}^2-2}{\abs{z+i}^2}.
\end{aligned}
$$
Thus $z\in L\Longleftrightarrow u+v<0$ and $u-v<0$.
These two inequalities describe exactly the wedge $3\pi/4<\arg w<5\pi/4$.

The inverse Möbius map is $M^{-1}\qty{w}=i\frac{1+w}{1-w}$.
Since $1\notin W$, it is defined on all of $W$, and the stated equivalences
show that $M^{-1}\qty{W}\subseteq L$. Hence $M$ is bijective.

Finally, $M'\qty{z}=\frac{2i}{\qty{z+i}^2}\neq0$
on $L$, because $-i$ is a boundary point of the lens. Thus $M$ is conformal.

:::

:::

::: {.pf-step #s2}

The removed slit satisfies $M\qty{[0,i)}=[-1,0)$.

::: pf-proof

For $z=iy$ with $0\leq y<1$, one has
$M\qty{iy}=\frac{y-1}{y+1}$.
As $y$ runs from $0$ to $1$, this runs monotonically from $-1$ toward $0$
without attaining $0$. Hence the image is exactly $[-1,0)$.

:::

:::

::: {.pf-step #s3}

The fourth-power map
$$
\begin{aligned}
P:W&\longrightarrow\CC\sm(-\infty,0],\\
P\qty{w}&=w^4,
\end{aligned}
$$
is a conformal bijection.

::: pf-proof

If $w=re^{i\theta}$ with $3\pi/4<\theta<5\pi/4$, then $3\pi<4\theta<5\pi$.
Subtracting $4\pi$ gives an argument in $\qty{-\pi,\pi}$, so $w^4$ lies in the
plane slit along the nonpositive real axis.

Conversely, for $\xi=Re^{i\phi}$ with $R>0$ and $-\pi<\phi<\pi$, there is a
unique fourth root $w=R^{1/4}e^{i\qty{\phi+4\pi}/4}$ whose argument lies in
$\qty{3\pi/4,5\pi/4}$. Thus $P$ is bijective.

Since $P'\qty{w}=4w^3\neq0$ on $W$, it is conformal.

:::

:::

::: {.pf-step #s4}

The composition $Q\qty{z}=M\qty{z}^4-1$ is a conformal bijection from the slit
lens $G$ onto $\CC\sm(-\infty,0]$.

::: pf-proof

By steps [](#s1){.pf-ref}, [](#s2){.pf-ref} and [](#s3){.pf-ref},
$P\circ M$ maps the unslit lens $L$ bijectively onto $\CC\sm(-\infty,0]$.
Step [](#s2){.pf-ref} gives $\qty{P\circ M}\qty{[0,i)}=(0,1]$.
Therefore removing the slit from $L$ removes exactly $(0,1]$ from the
slit-plane image: $\qty{P\circ M}\qty{G}=\CC\sm(-\infty,1]$.
Subtracting $1$ yields $Q\qty{G}=\CC\sm(-\infty,0]$.
Translation preserves conformality and bijectivity.

:::

:::

::: {.pf-step #s5}

On $\CC\sm(-\infty,0]$ take the principal logarithm and define
$s\qty{\xi}=\exp\!\qty{\frac12\Log\xi}$.
Then
$$
s:\CC\sm(-\infty,0]
\longrightarrow
R,
\qquad
R=\theset{\eta\in\CC:\operatorname{Re}\eta>0},
$$
is a conformal bijection.

::: pf-proof

For the principal argument $-\pi<\Arg\xi<\pi$, the argument of $s\qty{\xi}$
lies in $\qty{-\frac{\pi}{2},\frac{\pi}{2}}$, so $s\qty{\xi}\in R$.

Conversely, every $\eta\in R$ has argument in that interval, so
$\xi=\eta^2$ has principal argument in $\qty{-\pi,\pi}$ and satisfies
$s\qty{\xi}=\eta$. Thus $s$ is bijective.

Also $s'\qty{\xi}=\frac{s\qty{\xi}}{2\xi}\neq0$, so it is conformal.

:::

:::

::: {.pf-step}

A bijective conformal map from $G$ onto the upper half-plane is
$\boxed{F\qty{z}=i\,e^{\frac12\Log Q\qty{z}}}$,
where $\Log$ is the principal logarithm.

::: pf-proof

By steps [](#s4){.pf-ref} and [](#s5){.pf-ref}, $s\circ Q$ maps $G$
conformally and bijectively onto the right half-plane. Multiplication by $i$
sends the right half-plane onto
$\mathcal H=\theset{w\in\CC:\operatorname{Im}w>0}$.
Hence the stated $F$ is the required conformal bijection.

:::

:::

:::

:::
