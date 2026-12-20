---
schema: qual/card@1
id: P-BKF77-1
kind: problem
title: Diagonalize a $2\times2$ real matrix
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
  note: "Computed the characteristic polynomial, exhibited two independent real eigenvectors, and checked that their eigenbasis diagonalizes A."
- event: source-checked
  by: claude
  date: 2026-11-19
  note: >-
    Read in the retained sheet `assets/attachments/Fall77.pdf`: the statement is its Problem 1, and the printed words
    are the card's. The exam, the problem number and the file are now named in the solution's
    opening sentence. Not checked in this pass: the solution, which the edit does not touch.
---
::: {.problem}
Let
$$
A=\begin{pmatrix}7&15\\-2&-4\end{pmatrix}.
$$
Find a real matrix $B$ such that $B^{-1}AB$ is diagonal.
:::

::: {.solution}
This is Problem 1 of the Preliminary Exam, Fall 1977.

The characteristic polynomial of $A$ is
$$
\begin{aligned}
\det(A-\lambda I)
&=\det\begin{pmatrix}7-\lambda&15\\-2&-4-\lambda\end{pmatrix}\\
&=(7-\lambda)(-4-\lambda)+30\\
&=\lambda^2-3\lambda+2\\
&=(\lambda-1)(\lambda-2).
\end{aligned}
$$
Thus the eigenvalues are $1$ and $2$.

::: pf

::: pf-step

The vector $v_1=\binom{-5}{2}$ is an eigenvector of $A$ with eigenvalue $1$.

::: pf-proof

Here $A-I=\begin{pmatrix}6&15\\-2&-5\end{pmatrix}$, and $(A-I)v=0$ is equivalent to $2x+5y=0$, which $v_1$ satisfies; hence $Av_1=v_1$.

:::

:::

::: pf-step

The vector $v_2=\binom{-3}{1}$ is an eigenvector of $A$ with eigenvalue $2$.

::: pf-proof

Here $A-2I=\begin{pmatrix}5&15\\-2&-6\end{pmatrix}$, and $(A-2I)v=0$ is equivalent to $x+3y=0$, which $v_2$ satisfies; hence $Av_2=2v_2$.

:::

:::

::: pf-step

The matrix $B=\begin{pmatrix}-5&-3\\2&1\end{pmatrix}$ is invertible, and $B^{-1}AB=\boxed{\begin{pmatrix}1&0\\0&2\end{pmatrix}}$.

::: pf-proof

Its determinant is $(-5)(1)-(-3)(2)=1$, so $B$ is invertible. Since its columns are the eigenvectors $v_1,v_2$, $AB=B\begin{pmatrix}1&0\\0&2\end{pmatrix}$, and multiplying by $B^{-1}$ on the left gives $B^{-1}AB=\begin{pmatrix}1&0\\0&2\end{pmatrix}$.

:::

:::

:::

:::
