---
schema: qual/card@1
id: PR-6PENU
kind: proposition
title: Suspension isomorphism for the cohomology of spheres
slogan: 'Reduced cohomology of spheres shifts down by one under desuspension.'
classification:
  areas:
  - topology
  topics:
  - Cohomology
  - Homology
relations: []
review: draft
---

::: {.proposition}
For $n\geq 1$ and all $i$, the reduced integral cohomology groups of spheres satisfy
$$
\tilde H^i(S^n) \cong \tilde H^{i-1}(S^{n-1}).
$$
The augmented chain complex of a sphere is a chain complex of free abelian groups whose reduced homology is finitely generated and torsion-free, so the universal coefficient theorem gives $\tilde H^i(S^n)\cong\tilde H_i(S^n)$, and $\tilde H_i(S^n)\approx\ZZ$ for $i=n$ and $0$ otherwise; both sides of the displayed isomorphism are therefore $\ZZ$ exactly at $i=n$ [@Hat02, Corollary 2.14, p. 126 and Corollary 3.3, p. 196].
:::

::: {.remark}
The statement fails for unreduced cohomology: for $n\geq 2$, $H^1(S^n) = 0$ while $H^0(S^{n-1})\cong\ZZ$.
:::
