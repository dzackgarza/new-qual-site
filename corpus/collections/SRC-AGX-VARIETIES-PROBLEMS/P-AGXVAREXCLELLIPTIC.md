---
schema: qual/card@1
id: P-AGXVAREXCLELLIPTIC
kind: problem
title: The class group of $V\qty{y^2-x\qty{x^2-1}}$
classification:
  areas:
  - algebraic-geometry
  topics:
  - Class Groups
  - Weil Divisors
  - Elliptic Curves
relations: []
review: draft
audit:
- event: source-checked
  by: chatgpt
  date: 2026-09-20
  note: >-
    Read Zaidenberg Exercise 10.2 in the recorded source. Under the notes'
    standing algebraically-closed characteristic-zero convention, it asks for
    the affine elliptic cubic y^2=x(x^2-1) and states that every divisor is
    linearly equivalent to zero or to a point of the curve.
- event: source-corrected
  by: chatgpt
  date: 2026-09-20
  note: >-
    Made the source's standing base field and affine ambient space explicit
    on the standalone card.
- event: solution-written
  by: chatgpt
  date: 2026-09-20
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-20
  note: >-
    Checked smoothness and the unique point at infinity of the projective
    closure, the divisor restriction quotient by that point, the degree
    splitting of Pic, and the genus-one identification with Pic^0. Cross-
    checked the latter against PR-CRVGRP and FE-DIVP1E.
---

::: {.problem}
Let $k$ be an algebraically closed field of characteristic zero, and let
$X=V\qty{y^2-x\qty{x^2-1}}\subseteq\AA^2_k$.
Compute the divisor class group $\Cl\qty{X}$.
:::

::: {.solution}

Let $\overline X\subseteq\PP^2_k$ be the projective closure of $X$.

::: pf

::: pf-step
The curve $\overline X$ is a smooth plane cubic of genus $1$, and
$\overline X\setminus X=\theset{O}$ with $O=[0:1:0]$.

::: pf-proof
In homogeneous coordinates $[X:Y:Z]$, $\overline X=V\qty{F}$ with
$F=Y^2Z-X^3+XZ^2$. On the line at infinity $Z=0$, the equation is
$X^3=0$, so the only point at infinity is $O=[0:1:0]$. Moreover,
$F_Z=Y^2+2XZ$, so $F_Z\qty{O}=1$, and $O$ is smooth.

On the affine chart $Z=1$, a singular point would satisfy
$$
\begin{aligned}
y^2-x^3+x&=0,\\
2y&=0,\\
1-3x^2&=0.
\end{aligned}
$$
The second equation gives $y=0$, and the first then gives
$x\in\theset{0,1,-1}$. At these three values, $1-3x^2\in\theset{1,-2}$,
so the third equation cannot hold. Thus $\overline X$ is smooth everywhere.

A smooth plane cubic has genus $\frac{(3-1)(3-2)}2=1$.
Together with the chosen point $O$, this makes $\overline X$ an elliptic
curve.
:::

:::

::: {.pf-step #cl-equals-pic}
Since $X$ is smooth, $\Cl\qty{X}=\Pic\qty{X}$.

::: pf-proof
Every local ring of a smooth curve is a discrete valuation ring. Hence every
Weil divisor on $X$ is locally principal, so every Weil divisor is Cartier.
Therefore the Weil divisor class group and the Picard group coincide.
:::

:::

::: {.pf-step #pic-quotient-iso}
Restriction of divisors induces an isomorphism
$\Pic\qty{\overline X}\big/\ZZ[O]\xrightarrow{\sim}\Pic\qty{X}$.

::: pf-proof
Every divisor on $X$ is also a divisor on $\overline X$ whose support avoids
$O$, so restriction gives a surjection
$\Pic\qty{\overline X}\longrightarrow\Pic\qty{X}$.

Suppose a divisor class $[D]\in\Pic\qty{\overline X}$ restricts to zero in
$\Pic\qty{X}$. Then for some $g\in k\qty{X}^\times=k\qty{\overline X}^\times$
one has $D\restrict_X=\divisorof_X(g)$.
Consequently, $D-\divisorof_{\overline X}(g)$ is supported on the single
missing point $O$, so it equals $mO$ for some $m\in\ZZ$. Thus $[D]\in\ZZ[O]$.
Conversely, the divisor $O$ restricts to the zero divisor on $X$. Hence the
kernel is exactly $\ZZ[O]$, proving the quotient description.
:::

:::

::: {.pf-step #pic-quotient-pic0}
There is a canonical isomorphism
$\Pic\qty{\overline X}\big/\ZZ[O]\xrightarrow{\sim}\Pic^0\qty{\overline X}$.

::: pf-proof
The degree homomorphism $\deg:\Pic\qty{\overline X}\longrightarrow\ZZ$
has kernel $\Pic^0\qty{\overline X}$, and the map $n\longmapsto[nO]$
is a section because $\deg\qty{nO}=n$. Therefore
$\Pic\qty{\overline X}\cong\Pic^0\qty{\overline X}\oplus\ZZ[O]$.
Quotienting by the second summand gives the displayed isomorphism.
:::

:::

::: {.pf-step #abel-jacobi-iso}
The Abel--Jacobi map
$$
\begin{aligned}
\alpha\colon\overline X\qty{k}&\longrightarrow\Pic^0\qty{\overline X},\\
P&\longmapsto[P-O]
\end{aligned}
$$
is an isomorphism of groups.

::: pf-proof
Let $D$ be a divisor of degree $0$ on $\overline X$. Since $\overline X$ has
genus $1$, Riemann--Roch applied to the degree-one divisor $D+O$ gives
$\ell\qty{D+O}=1$. Hence there is a unique effective divisor of degree $1$ in
the class of $D+O$. Such a divisor is a single point $P$, so $D\sim P-O$.
This proves surjectivity of $\alpha$.

If $P-O\sim Q-O$,
then $P$ and $Q$ are effective divisors in the same degree-one complete
linear system. The uniqueness just proved gives $P=Q$, so $\alpha$ is
injective.

Under the usual elliptic-curve group law with identity $O$, this bijection is
a group isomorphism ([[PR-CRVGRP|the elliptic-curve group law]]).
:::

:::

::: {.pf-step #class-group-formula}
The divisor class group of the affine curve is
$\boxed{\Cl\qty{X}\cong\overline X\qty{k}}$, where $\overline X\qty{k}$ carries
its elliptic-curve group law with identity $O=[0:1:0]$.

::: pf-proof
Combining steps [](#cl-equals-pic){.pf-ref}, [](#pic-quotient-iso){.pf-ref}, [](#pic-quotient-pic0){.pf-ref} and [](#abel-jacobi-iso){.pf-ref} gives
$$
\begin{aligned}
\Cl\qty{X}&\cong\Pic\qty{X}\cong\Pic\qty{\overline X}/\ZZ[O]\\
&\cong\Pic^0\qty{\overline X}\cong\overline X\qty{k}.
\end{aligned}
$$
:::

:::

::: pf-step
Equivalently, every divisor on $X$ is linearly equivalent either to
$0$ or to a point $P\in X\qty{k}$.

::: pf-proof
Under the isomorphism of step [](#class-group-formula){.pf-ref}, the identity
element $O\in\overline X\qty{k}$ corresponds to the zero class because the
divisor $O$ disappears on $X=\overline X\setminus\theset{O}$.

Every other point of $\overline X\qty{k}$ lies in $X\qty{k}$. For
$P\in X\qty{k}$,
the degree-zero class $[P-O]$ on $\overline X$ restricts to the divisor class
$[P]$ on $X$. Hence every nonzero class of $\Cl\qty{X}$ is represented by a
point of $X$.
:::

:::

:::

:::
