---
title: Fixed point theorems
order: 242
topics:
- Fixed Points
- Lefschetz Fixed Point Theorem
- Borsuk-Ulam Theorem
- Hairy Ball Theorem
- Antipodal Map
---

# Fixed point theorems

The Lefschetz number of a self-map is the alternating sum of the traces of the induced maps on rational homology, and it exists to be compared with the fixed-point set: a nonvanishing Lefschetz number forces a fixed point, and Brouwer's theorem is the case of that criterion with the homology known in advance. Borsuk--Ulam, the ham sandwich theorem and the hairy ball theorem are consequences of the degree of the antipodal map instead [@Hat02, Corollary 2B.7; Theorem 2.28]. Both the number and the criterion are stated for a finite simplicial complex, or a retract of one, and the hypothesis is not removable.

[[D-3UY5O]]

[[T-S2OLJ|Brouwer's theorem]], the [[T-BX4LD|Lefschetz fixed point theorem]], the [[T-WNOWY|Borsuk--Ulam theorem]], the [[T-HAMS1|ham sandwich theorem]], and the [[T-VQTR6|hairy ball theorem]].

[[T-S2OLJ]]

[[T-BX4LD]]

::: {.remark}
Brouwer's theorem is also the case $X = D^n$ of the Lefschetz fixed point theorem: $D^n$ is contractible, so $H_0(D^n;\QQ) = \QQ$, all higher homology vanishes, and every self-map $f$ has Lefschetz number $\tau(f) = \tr\qty{f_*\colon H_0(D^n;\QQ)\to H_0(D^n;\QQ)} = 1 \neq 0$.
The converse of the implication fails: the reflection $R_1$ of $S^2$ fixes the circle $x_1=0$ and has $\tau(R_1) = 1+\deg R_1 = 1-1 = 0$, so a vanishing Lefschetz number does not exclude a fixed point.

:::

## Borsuk--Ulam

[[T-WNOWY]]

::: {.remark}
For $n=1$, [[T-WNOWY|Borsuk--Ulam]] says that every continuous odd function $S^1\to\RR$ has a zero.
:::

[[T-HAMS1]]

## Hairy ball theorem

[[T-VQTR6]]

::: {.example}
Every odd-dimensional sphere $S^{2n+1}\subseteq\CC^{n+1}$ admits the nonvanishing tangent vector field $v(z)=iz$, the construction behind the [[T-VQTR6|hairy ball theorem]].

:::
