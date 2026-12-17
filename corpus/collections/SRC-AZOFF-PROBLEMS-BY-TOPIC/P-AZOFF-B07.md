---
schema: qual/card@1
id: P-AZOFF-B07
kind: problem
title: Implicit function theorem from the inverse function theorem
classification:
  areas: [real-analysis]
  topics:
  - Implicit Function Theorem
  - Inverse Function Theorem
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Several variables, Problem 7, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Stated the finite-dimensional C^r implicit function theorem for
    F:R^n x R^m -> R^m with invertible partial derivative in the y variables.
    Derived it from the inverse function theorem by applying that theorem to
    H(x,y)=(x,F(x,y)); DH is block triangular with invertible diagonal blocks.
    The local inverse has form (x,G(x,z)), and phi(x)=G(x,F(a,b)) gives the
    implicit graph and derivative formula. The source compilation contains no
    worked solution.
---

::: {.problem}
State the most general (real) version of the implicit function theorem you know and outline how it can be proved from the corresponding version of the (real) inverse function theorem.
:::

::: {.solution}
Let $U\subseteq\RR^n\times\RR^m$ be open, let $F:U\longrightarrow\RR^m$
be $C^r$ for some $1\leq r\leq\infty$, and let $\qty{a,b}\in U$.
Put $c=F\qty{a,b}$.

::: pf

::: {.pf-step}

If the partial derivative $D_yF\qty{a,b}:\RR^m\longrightarrow\RR^m$
is invertible, then there are neighborhoods
$$
a\in A\subseteq\RR^n,
\qquad
b\in B\subseteq\RR^m
$$
and a unique $C^r$ map $\phi:A\longrightarrow B$
with $\phi\qty{a}=b$ such that, for $\qty{x,y}\in A\times B$,
$$
\boxed{
F\qty{x,y}=c
\quad\Longleftrightarrow\quad
y=\phi\qty{x}.
}
$$
Moreover,
$D\phi\qty{x}=-\qty{D_yF\qty{x,\phi\qty{x}}}^{-1}D_xF\qty{x,\phi\qty{x}}$
after the neighborhoods are chosen sufficiently small.

::: pf-proof

::: {.pf-step #s1-1}

Define
$$
H:U\longrightarrow\RR^n\times\RR^m,
\qquad
H\qty{x,y}=\qty{x,F\qty{x,y}}.
$$
Then
$$
DH\qty{a,b}
=
\begin{pmatrix}
I_n&0\\
D_xF\qty{a,b}&D_yF\qty{a,b}
\end{pmatrix}
$$
is invertible.

::: pf-proof

The derivative formula follows directly from the two components of $H$.
It is block lower triangular. Its diagonal blocks are $I_n$ and
$D_yF\qty{a,b}$, both invertible, so $DH\qty{a,b}$ is invertible.

:::

:::

::: {.pf-step}

The inverse function theorem gives neighborhoods
$$
\qty{a,b}\in W\subseteq U,
\qquad
\qty{a,c}\in Z\subseteq\RR^n\times\RR^m
$$
such that $H\restrict_W:W\longrightarrow Z$
is a $C^r$ diffeomorphism.

::: pf-proof

Step [](#s1-1){.pf-ref} is exactly the invertibility hypothesis of the inverse function
theorem at $\qty{a,b}$.

:::

:::

::: {.pf-step}

After shrinking $Z$ to a product neighborhood if necessary, the local
inverse has the form $H^{-1}\qty{x,z}=\qty{x,G\qty{x,z}}$
for a $C^r$ map $G$.

::: pf-proof

Because $Z$ is open and contains $\qty{a,c}$, it contains a product
$A_0\times C$
of neighborhoods of $a$ and $c$. Restrict the inverse to this product.

If $H\qty{u,v}=\qty{x,z}$,
then the first component of the definition of $H$ gives $u=x$. Therefore
the first component of $H^{-1}\qty{x,z}$ is always $x$, so the inverse has the
claimed form. Since $H^{-1}$ is $C^r$, so is $G$.

:::

:::

::: {.pf-step}

Define $\phi\qty{x}=G\qty{x,c}$.
After shrinking $A_0$ to a neighborhood $A$ of $a$ and choosing a
neighborhood $B$ of $b$, one has $\phi:A\to B$
and, for $\qty{x,y}\in A\times B$,
$F\qty{x,y}=c\quad\Longleftrightarrow\quad y=\phi\qty{x}$.

::: pf-proof

Since $H^{-1}\qty{a,c}=\qty{a,b}$,
we have $G\qty{a,c}=b$. Since $W$ is open, choose neighborhoods $A_1$ of $a$
and $B$ of $b$ such that $A_1\times B\subseteq W$.
By continuity of $x\mapsto G\qty{x,c}$ at $a$, shrink to a neighborhood
$A\subseteq A_0\cap A_1$
such that $\phi\qty{A}\subseteq B$. Then $A\times B\subseteq W$ as required.

For $x\in A$,
$$
H\qty{x,\phi\qty{x}}
=
H\qty{H^{-1}\qty{x,c}}
=
\qty{x,c},
$$
so $F\qty{x,\phi\qty{x}}=c$.

Conversely, if $\qty{x,y}\in A\times B$ and $F\qty{x,y}=c$, then
$H\qty{x,y}=\qty{x,c}$.
Since $H\restrict_W$ is injective and $H\qty{x,\phi\qty{x}}=\qty{x,c}$,
we get $y=\phi\qty{x}$. This proves the local graph description and uniqueness.

:::

:::

::: {.pf-step}

The derivative of the implicit function is
$D\phi\qty{x}=-\qty{D_yF\qty{x,\phi\qty{x}}}^{-1}D_xF\qty{x,\phi\qty{x}}$.

::: pf-proof

By continuity of $D_yF$ and invertibility at $\qty{a,b}$, the neighborhoods may
be shrunk so that $D_yF\qty{x,\phi\qty{x}}$
is invertible for every $x\in A$. Differentiate the identity
$F\qty{x,\phi\qty{x}}=c$.
The chain rule gives
$D_xF\qty{x,\phi\qty{x}}+D_yF\qty{x,\phi\qty{x}}D\phi\qty{x}=0$.
Multiplying by the inverse of $D_yF\qty{x,\phi\qty{x}}$ gives the formula.

:::

:::

:::

:::

:::

:::
