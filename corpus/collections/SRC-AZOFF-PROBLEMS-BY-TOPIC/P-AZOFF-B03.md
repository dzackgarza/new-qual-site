---
schema: qual/card@1
id: P-AZOFF-B03
kind: problem
title: Real differentiability, the inverse function theorem, and complex differentiability in $\RR^2$
classification:
  areas: [real-analysis]
  topics:
  - Differentiation
  - Inverse Function Theorem
  - Cauchy-Riemann
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Several variables, Problem 3, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Gave the linear-remainder definition of real differentiability and a
    standard C^1 inverse-function theorem in R^2. For the complex criterion,
    proved that real differentiability upgrades to complex differentiability
    exactly when the real derivative is C-linear, equivalently when its
    matrix has the Cauchy-Riemann form. The source compilation contains no
    worked solution for this problem.
---

::: {.problem}
Let $f \colon \RR^{2} \to \RR^{2}$.

(a) Define in terms of linear transformations, what it means for $f$ to be differentiable at a point $(a, b) \in \RR^{2}$.

(b) State a version of the inverse function theorem in this setting.

(c) Identifying $\CC$ with $\RR^{2}$ in the usual way, give, with proof, a necessary and sufficient condition for a function satisfying the definition of real differentiability in part (a) to be complex differentiable at the point $a + ib$.
:::

::: {.solution}
Put $p=\qty{a,b}\in\RR^2$ and $z_0=a+ib\in\CC$.
When convenient, write $f=\qty{u,v}$
and identify $\qty{x,y}\in\RR^2$ with $x+iy\in\CC$.

::: pf

::: {.pf-step #s1}

Part (a): $f$ is real differentiable at $p$ exactly when there is a
real-linear map $L:\RR^2\longrightarrow\RR^2$
such that
$\lim_{h\to0}\frac{\norm{f\qty{p+h}-f\qty{p}-Lh}}{\norm h}=0$.
In that case $L$ is unique and is denoted $Df\qty{p}$.

::: pf-proof

The limit condition is the definition of Fréchet differentiability in
finite-dimensional real vector spaces.

For uniqueness, suppose both $L$ and $M$ satisfy the condition. For every
fixed nonzero $w\in\RR^2$ and every nonzero real $t$,
$\frac{\norm{\qty{L-M}\qty{tw}}}{\abs t\,\norm w}=\frac{\norm{\qty{L-M}w}}{\norm w}$.
On the other hand,
$\qty{L-M}\qty{tw}=\qty{f\qty{p+tw}-f\qty{p}-M\qty{tw}}-\qty{f\qty{p+tw}-f\qty{p}-L\qty{tw}}$,
so the defining limits for $L$ and $M$ force the left-hand side to tend to
$0$ as $t\to0$. Thus $\qty{L-M}w=0$ for every nonzero $w$, and the same is
trivial for $w=0$. Hence $L=M$.

:::

:::

::: {.pf-step}

Part (b): a version of the inverse function theorem is the following.
If $f$ is $C^1$ on a neighborhood of $p$ and
$\det Df\qty{p}\neq0$,
then there are open neighborhoods
$$
p\in U\subseteq\RR^2,
\qquad
f\qty{p}\in V\subseteq\RR^2
$$
such that
$f\restrict_U:U\longrightarrow V$
is a $C^1$ diffeomorphism. Moreover,
$D\qty{f\restrict_U^{-1}}\qty{f\qty{x}}=\qty{Df\qty{x}}^{-1}$
for $x\in U$ after $U$ is chosen small enough that $Df\qty{x}$ remains
invertible.

::: pf-proof

This is the inverse function theorem specialized to maps
$\RR^2\to\RR^2$.

:::

:::

::: {.pf-step #s3}

If the real-differentiable map $f$ is complex differentiable at
$z_0$, then $Df\qty{p}$ is complex-linear.

::: pf-proof

Let $\lambda=f_{\CC}'\qty{z_0}$.
Complex differentiability means
$$
f\qty{z_0+h}-f\qty{z_0}
=
\lambda h+r\qty{h},
\qquad
\frac{\abs{r\qty{h}}}{\abs h}\longrightarrow0.
$$
Under the identification $\CC\cong\RR^2$, multiplication by $\lambda$ is a
real-linear map. This estimate therefore also exhibits
multiplication by $\lambda$ as the real derivative of $f$ at $p$. By the
uniqueness in step [](#s1){.pf-ref},
$Df\qty{p}\qty{h}=\lambda h$.
Hence $Df\qty{p}$ is complex-linear.

:::

:::

::: {.pf-step #s4}

A real-linear map $L:\CC\to\CC$ is complex-linear if and only if
$L\qty{ih}=iL\qty{h}$
for every $h\in\CC$.

::: pf-proof

Complex-linearity immediately implies that identity.

Conversely, suppose the identity holds. For
$\alpha+i\beta\in\CC$
and $h\in\CC$, real-linearity gives
$$
\begin{aligned}
L\qty{\qty{\alpha+i\beta}h}
&=
\alpha L\qty{h}+\beta L\qty{ih}\\
&=
\alpha L\qty{h}+i\beta L\qty{h}\\
&=
\qty{\alpha+i\beta}L\qty{h}.
\end{aligned}
$$
Thus $L$ is complex-linear.

:::

:::

::: {.pf-step #s5}

If $f=\qty{u,v}$ is real differentiable at $p$, then $Df\qty{p}$ is
complex-linear if and only if the Cauchy--Riemann equations
$$
u_x\qty{p}=v_y\qty{p},
\qquad
u_y\qty{p}=-v_x\qty{p}
$$
hold.

::: pf-proof

Real differentiability gives
$$
Df\qty{p}
=
\begin{pmatrix}
u_x\qty{p}&u_y\qty{p}\\
v_x\qty{p}&v_y\qty{p}
\end{pmatrix}.
$$
Let
$$
J=
\begin{pmatrix}
0&-1\\
1&0
\end{pmatrix},
$$
the real matrix of multiplication by $i$. By step [](#s4){.pf-ref}, $Df\qty{p}$ is
complex-linear exactly when
$Df\qty{p}J=JDf\qty{p}$.
Writing out this matrix equation gives
$$
u_x\qty{p}=v_y\qty{p},
\qquad
u_y\qty{p}=-v_x\qty{p}.
$$

:::

:::

::: {.pf-step #s6}

Conversely, if the Cauchy--Riemann equations in step [](#s5){.pf-ref} hold, then
$f$ is complex differentiable at $z_0$.

::: pf-proof

By step [](#s5){.pf-ref}, the real derivative $Df\qty{p}$ is complex-linear. Hence there is
some $\lambda\in\CC$ such that
$Df\qty{p}\qty{h}=\lambda h$.
Real differentiability gives
$$
f\qty{z_0+h}-f\qty{z_0}
=
\lambda h+r\qty{h},
\qquad
\frac{\abs{r\qty{h}}}{\abs h}\longrightarrow0.
$$
For $h\neq0$,
$\frac{f\qty{z_0+h}-f\qty{z_0}}h=\lambda+\frac{r\qty{h}}h$.
Since
$$
\abs{\frac{r\qty{h}}h}
=
\frac{\abs{r\qty{h}}}{\abs h}
\longrightarrow0,
$$
the complex difference quotient tends to $\lambda$. Thus $f$ is complex
differentiable at $z_0$.

:::

:::

::: {.pf-step}

Part (c): for a real-differentiable $f=\qty{u,v}$,
$$
\boxed{
f\text{ is complex differentiable at }a+ib
\iff
\begin{cases}
u_x\qty{a,b}=v_y\qty{a,b},\\
u_y\qty{a,b}=-v_x\qty{a,b}.
\end{cases}
}
$$
Equivalently, $Df\qty{a,b}$ is complex-linear.

::: pf-proof

Necessity follows from steps [](#s3){.pf-ref} and [](#s5){.pf-ref}. Sufficiency follows from steps
[](#s5){.pf-ref} and [](#s6){.pf-ref}.

:::

:::

:::

:::
