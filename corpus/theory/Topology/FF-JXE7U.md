---
schema: qual/card@1
id: FF-JXE7U
kind: fact
title: $\Hom_R(R,A)\cong A$
slogan: 'An $R$-linear map out of $R$ is determined uniquely by the image of $1$.'
prompts:
- What is $\Hom_R(R, A)$ for a left $R$-module $A$?
classification:
  areas:
  - topology
  topics:
  - Modules
  - Homological Algebra
relations: []
review: draft
---

::: {.fact}
Let $R$ be a ring with $1$ and $A$ a unitary left $R$-module.
With the left $R$-module structure $(sf)(r)\coloneqq f(rs)$ on $\Hom_R(R,A)$, which is the action of Theorem IV.4.8(iii) with $S\coloneqq R$ acting on the left of the $R$-$R$ bimodule $R$, the evaluation map $f\mapsto f(1)$ is an isomorphism of left $R$-modules, with inverse sending $a\in A$ to $f_a$ defined by $f_a(r)\coloneqq ra$ [@Hun74, Theorem IV.4.9, p. 203 and Theorem IV.4.8(iii), p. 203].
When $R$ is commutative, this module structure is the pointwise action $(sf)(r)=sf(r)$ [@Hun74, the remark following Theorem IV.4.8, p. 204].
:::
