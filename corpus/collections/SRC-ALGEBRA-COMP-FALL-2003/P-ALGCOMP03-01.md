---
schema: qual/card@1
id: P-ALGCOMP03-01
kind: problem
title: Coprime subgroup indices and conjugates of a proper subgroup
classification:
  areas:
  - algebra
  topics:
  - Cosets and Lagrange
  - Conjugacy
relations: []
review: draft
audit:
- event: solution-written
  by: gpt-5.6-sol
  date: 2026-09-13
- event: solution-reviewed
  by: gpt-5.6-sol
  date: 2026-09-13
  note: Verified the finite-index divisibility argument in part (a) and the strict conjugate-union counting bound in part (b).
- event: source-checked
  by: claude
  date: 2026-11-19
  note: >-
    Read in the retained document `assets/attachments/Sample_Comp_Fa03Alg.pdf`: the statement is item 1(a) of the Fall 2003 sample comprehensive examination, and its printed words are
    the card's. The item and the file are now named in the solution's opening sentence. Not
    checked in this pass: the argument, which the edit does not touch.
---
::: {.problem}
(a) If $A$ and $B$ are subgroups of finite index in a group $G$, and $[G:A]$ and $[G:B]$ are relatively prime, prove that $G=AB$.

(b) If $H$ is a proper subgroup of a finite group $G$, prove that
$$
\bigcup_{x\in G}x^{-1}Hx\ne G.
$$
:::

::: {.solution}

::: pf

::: {.pf-step}

(a) If $\bqty{G:A}$ and $\bqty{G:B}$ are coprime, then $\boxed{G=AB}$.

::: pf-proof

Set $m=\bqty{G:A}$ and $n=\bqty{G:B}$. Both are finite and $\gcd\qty{m,n}=1$. By multiplicativity of finite index,
$$
\begin{aligned}
\bqty{G:A\cap B}&=\bqty{G:A}\bqty{A:A\cap B}\\
&=m\bqty{A:A\cap B},
\end{aligned}
$$
and also
$$
\begin{aligned}
\bqty{G:A\cap B}&=\bqty{G:B}\bqty{B:A\cap B}\\
&=n\bqty{B:A\cap B}.
\end{aligned}
$$
Hence $m\bqty{A:A\cap B}=n\bqty{B:A\cap B}$. Since $\gcd\qty{m,n}=1$, it follows that $n\mid\bqty{A:A\cap B}$.

On the other hand, the map
$$
\begin{aligned}
A/\qty{A\cap B}&\longrightarrow G/B,\\
a\qty{A\cap B}&\longmapsto aB
\end{aligned}
$$
is injective. Therefore
$$
\bqty{A:A\cap B}\le \bqty{G:B}=n.
$$
Combining the divisibility with this inequality gives $\bqty{A:A\cap B}=n$. Thus the $A$-orbit of the coset $B$ in $G/B$ has size $n$, which is the total number of cosets. Hence that orbit is all of $G/B$. Therefore every $g\in G$ satisfies $gB=aB$ for some $a\in A$, so $g\in aB\subseteq AB$.

:::

:::

::: {.pf-step}

(b) If $H$ is a proper subgroup of a finite group $G$, then $\boxed{\bigcup_{x\in G}x^{-1}Hx\ne G}$.

::: pf-proof

Let $N=N_G\qty{H}=\theset{g\in G:g^{-1}Hg=H}$. The number of distinct conjugates of $H$ is $r=\bqty{G:N}$. Every conjugate has $\cardinality{H}$ elements, and all conjugates contain the identity. Therefore, even if we ignore every other possible overlap, $\cardinality{\bigcup_{x\in G}x^{-1}Hx}\le 1+r\qty{\cardinality{H}-1}$. Since $H\le N$, we have $\cardinality{N}\ge\cardinality{H}$, hence
$$
r=\bqty{G:N}\le \bqty{G:H}=\frac{\cardinality{G}}{\cardinality{H}}.
$$
Thus
$$
\begin{aligned}
\cardinality{\bigcup_{x\in G}x^{-1}Hx}
&\le
1+\frac{\cardinality{G}}{\cardinality{H}}\qty{\cardinality{H}-1}\\
&=1+\cardinality{G}-\frac{\cardinality{G}}{\cardinality{H}}.
\end{aligned}
$$
Because $H$ is proper,
$$
\bqty{G:H}=\frac{\cardinality{G}}{\cardinality{H}}\ge2.
$$
Therefore
$$
1+\cardinality{G}-\frac{\cardinality{G}}{\cardinality{H}}\le \cardinality{G}-1<\cardinality{G}.
$$

:::

:::

:::

:::
