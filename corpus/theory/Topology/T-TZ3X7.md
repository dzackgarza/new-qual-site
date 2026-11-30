---
schema: qual/card@1
id: T-TZ3X7
kind: theorem
title: Künneth formula for homology
slogan: 'Product homology is tensor product plus a one-degree-shifted Tor correction.'
classification:
  areas:
    - topology
  topics:
    - Homology
    - Product Topology
    - Homological Algebra
relations: []
review: draft
prompts:
  - State the Künneth isomorphism in the torsion-free case.
---

::: {.theorem}
Let $X, Y$ be CW complexes and $R$ a principal ideal domain.
For each $k$ there is a natural short exact sequence
$$
0 \to \bigoplus_{i+j=k} H_{i}(X; R) \tensor_{R} H_{j}(Y; R) \to H_{k}(X\cross Y; R) \to \bigoplus_{i+j=k-1} \Tor^R_1\qty{H_{i}(X; R), H_{j}(Y; R)} \to 0
,$$
and it splits, though not naturally:
$$
H_{k}(X\cross Y; R) \cong \qty{ \bigoplus_{i+j = k} H_{i}(X;R) \tensor_R H_{j}(Y;R) } \oplus \bigoplus_{i+j = k-1}\Tor^R_1\qty{H_{i}(X;R), H_{j}(Y;R)}
$$
[@Hat02, Theorem 3B.6].
:::

::: {.remark title="A homology-free factor removes the Tor term"}
If $H_i(X;R)$ is free over $R$ for every $i$, the cross product gives an isomorphism
$$
\bigoplus_{i+j=k}H_i(X;R)\tensor_R H_j(Y;R)\xrightarrow{\ \sim\ }H_k(X\cross Y;R).
$$
When $R$ is a field, every $H_i(X;R)$ satisfies this hypothesis.
:::
