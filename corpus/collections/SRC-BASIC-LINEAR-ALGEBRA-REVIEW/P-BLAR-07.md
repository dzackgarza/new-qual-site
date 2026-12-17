---
schema: qual/card@1
id: P-BLAR-07
kind: problem
title: Decide linearity and find transformation matrices
classification:
  areas: [prelim]
  topics:
  - Linear Transformations
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Review Problem 7 in the deterministic MinerU Flash extraction assets/attachments/Basic_Linear_Algebra_Review_extracted.md. In part (d), the deterministic source declares a map from R^3 to R^2 but writes the input as T(x,y); the card preserves this mismatch explicitly rather than silently inventing a third argument.
- event: solution-written
  by: OpenMath OS (deepseek-v4.1-flash)
  date: 2026-12-12
  note: >-
    Part (c) inferred linearity and the matrix from the images of the two
    standard basis vectors alone, which determines a linear map but does not
    show that the rotation, given for every input, is that map. The proof now
    writes z = x + iy = r e^{i phi} and uses r e^{i(phi + theta)} =
    e^{i theta} z to obtain T(x,y) = (x cos theta - y sin theta,
    x sin theta + y cos theta) for every input, which is multiplication by the
    displayed matrix. The statement and the matrix are unchanged. Recorded in
    COMPLAINTS.md under QUAL-05; no certificate covers this card, so the
    correction is a rewrite of the solution rather than a solution-corrected
    event.
---

::: {.problem}
Decide which of the following transformations are linear. For those that are, find the matrix of the transformation (using the standard bases):

(a) $T\colon \RR^2 \to \RR^2$ is defined by $T(x,y) = (2x, y)$

(b) $T\colon \RR^2 \to \RR^2$ is defined by $T(x,y) = (x+1, y+2)$

(c) $T\colon \RR^2 \to \RR^2$ rotates an object by an angle of $\pi/3$

(d) $T\colon \RR^3 \to \RR^2$ is defined by $T(x,y) = (x+2y, x+3y)$
:::

::: {.solution}
The standard ordered bases are used in every matrix representation, and a positive planar rotation is counterclockwise about the origin.

::: pf

::: pf-step
In part (a), $T$ is linear, with matrix $\boxed{\begin{bmatrix}2&0\\0&1\end{bmatrix}}$.

::: pf-proof
For $(x,y)\in\RR^2$, $T(x,y)=x(2,0)+y(0,1)$. Thus $T$ is given by multiplication by the matrix in the claim, hence is linear.
:::

:::

::: pf-step
In part (b), $T$ is $\boxed{\text{not linear}}$.

::: pf-proof
A linear map must send the zero vector to the zero vector, but here $T(0,0)=(1,2)\neq(0,0)$.
:::

:::

::: pf-step
In part (c), the rotation is linear, with matrix $\boxed{\begin{bmatrix}\tfrac12&-\tfrac{\sqrt3}{2}\\\tfrac{\sqrt3}{2}&\tfrac12\end{bmatrix}}$.

::: pf-proof
Write a point of the plane as $z=x+iy=re^{i\varphi}$ with $r=\abs z\ge0$ and $\varphi$ an argument of $z$. A rotation through $\theta$ fixes $0$ and sends $z$ to $re^{i(\varphi+\theta)}=e^{i\theta}z$ by the angle-addition law, so for every input $T(x,y)=e^{i\theta}(x+iy)=(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$. Thus $T$ is multiplication by the real matrix
$$
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix},
$$
which is linear, and substituting $\theta=\pi/3$ gives the matrix in the claim.

:::

:::

::: pf-step
In part (d), the source as written does $\boxed{\text{not define a map }\RR^3\to\RR^2}$, so its linearity and a $2\times3$ transformation matrix are not determined.

::: pf-proof
An element of $\RR^3$ has three coordinates, whereas the rule as printed accepts only two inputs, $T(x,y)$. No dependence on a third coordinate is specified, so the rule does not assign an output to a general element $(x,y,z)\in\RR^3$.

If the formula is instead read literally as a map $\RR^2\to\RR^2$, it is linear and has matrix
$$
\begin{bmatrix}1&2\\1&3\end{bmatrix},
$$
because $(x+2y,x+3y)^T=\begin{bmatrix}1&2\\1&3\end{bmatrix}(x,y)^T$. This observation does not determine which $\RR^3\to\RR^2$ map the source intended.

:::

:::

:::

:::

::: {.remark}
In part (d) the declared domain is $\RR^3$, but the formula has two input variables. As a map $\RR^2\to\RR^2$, $T(x,y)=(x+2y,x+3y)$ is linear with matrix $\begin{pmatrix}1&2\\1&3\end{pmatrix}$.
:::
