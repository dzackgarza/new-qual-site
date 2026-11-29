---
schema: qual/card@1
id: FF-WZDSS
kind: fact
title: $\Ext^*_{\ZZ}(\ZZ/n, A)$
slogan: 'For $\ZZ/n$, $\Ext^0$ detects $n$-torsion, $\Ext^1$ is quotient by $n$, and higher $\Ext$ vanishes.'
prompts:
- What is $\Ext^*_{\ZZ}(\ZZ/n, A)$?
classification:
  areas:
  - topology
  topics:
  - Homological Algebra
relations: []
review: draft
---

::: {.fact}
Let $n\geq 1$, let $A$ be an abelian group, and let $A[n]\coloneqq\theset{a\in A \st na = 0}$.
The groups [[D-BYIZA|$\Ext^k_{\ZZ}(\ZZ/n,A)$]] are computed by the free resolution $0\to\ZZ\xrightarrow{n}\ZZ\to\ZZ/n\to0$ and the identification $\Ext^0=\Hom$:
$$
\Ext^0_{\ZZ}(\ZZ/n, A)\cong\Hom(\ZZ/n, A)\cong A[n],\qquad
\Ext^1_{\ZZ}(\ZZ/n, A)\cong A/nA,\qquad
\Ext^k_{\ZZ}(\ZZ/n, A) = 0\quad (k\geq 2)
$$
The displayed resolution is exact for every $n\geq1$, not only for prime $n$, and applying $\Hom(-,A)$ to it gives $0\to\Hom(\ZZ,A)\xrightarrow{n}\Hom(\ZZ,A)\to0$; with $\Hom(\ZZ,A)\cong A$ this is the complex $0\to A\xrightarrow{n}A\to0$, whose cohomology is $A[n]$ in degree $0$ and $A/nA$ in degree $1$; this is Weibel's computation of $\Ext^*_{\ZZ}(\ZZ/p,A)$ from the same resolution with the letter $p$ read as $n$ [@Wei94, Calculation 3.3.2].
The vanishing in degrees $k\geq2$ holds for all abelian groups $A$ and all $n$ [@Wei94, Lemma 3.3.1].
:::
