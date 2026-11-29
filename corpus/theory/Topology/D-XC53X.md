---
schema: qual/card@1
id: D-XC53X
kind: definition
title: Degree of a map of spheres
classification:
  areas:
  - topology
  topics:
  - Degree
  - Homology
relations: []
review: draft
---

::: {.definition}
Let $n\geq 1$ and let $f\colon S^n \to S^n$ be a continuous map.
Since $H^n(S^n;\ZZ) \cong \ZZ$, the induced homomorphism $f^*\colon H^n(S^n;\ZZ) \to H^n(S^n;\ZZ)$ is multiplication by a unique integer $d$, that is, $f^*(u) = d\,u$ for every $u\in H^n(S^n;\ZZ)$.
The \dfn{degree} of $f$ is $\deg f \coloneqq d$ [@Hat02, §2.2].
:::

::: {.proposition}
Let $n\geq 1$ and let $f\colon S^n\to S^n$ be continuous.
Then $\deg f$ equals the integer $d'$ with $f_*(v) = d'\,v$ for every $v\in H_n(S^n;\ZZ)$ [@Hat02, §2.2, “Degree”].
:::
