---
schema: qual/card@1
id: T-O44GI
kind: theorem
title: Covering space actions and their quotients
slogan: 'A properly discontinuous group action produces a normal cover whose deck group is the acting group.'
classification:
  areas:
  - topology
  topics:
  - Covering Spaces
  - Group Actions
  - Fundamental Group
relations: []
review: draft
---

::: {.theorem}
Let a group $G$ act on a space $Y$ such that each $y\in Y$ has a neighborhood $U$ with $g_1U\cap g_2U = \emptyset$ whenever $g_1\neq g_2$ in $G$.
Then

1. the quotient map $p\colon Y \to Y/G$, $p(y) = Gy$, is a normal covering space;

2. if $Y$ is path-connected, then $G$ is the group of [[D-4VGAW|deck transformations]] of $p$;

3. if $Y$ is path-connected and locally path-connected, then $G\cong \pi_1(Y/G) / p_*(\pi_1(Y))$

[@Hat02, Proposition 1.40].
:::

::: {.remark title="Variations"}
If $Y$ is simply connected and locally path-connected, then $p$ is a universal cover and (3) reads $\pi_1(Y/G)\cong G$ [@Hat02].
:::
