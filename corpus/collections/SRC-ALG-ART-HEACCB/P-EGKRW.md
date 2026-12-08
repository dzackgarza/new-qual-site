---
schema: qual/card@1
id: P-EGKRW
kind: problem
title: The ideal $(2,x)$ in $\ZZ[x]$ is not a direct sum of nontrivial cyclic modules
classification:
  areas:
  - algebra
  topics:
  - Free Modules
  - Ideals
  - Principal Ideal Domains
relations: []
review: draft
audit:
- event: source-checked
  by: OpenAI
  date: 2026-09-09
- event: solution-written
  by: OpenAI
  date: 2026-09-09
- event: solution-reviewed
  by: OpenAI
  date: 2026-09-09
---
::: {.problem}
Let $I = (2, x)$ be an ideal in $R = \ZZ[x]$, and show that $I$ is not a direct sum of nontrivial cyclic $R\dash$modules.
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

The ideal $I$ is torsionfree and has rank $1$ as an $R$-module.

::: pf-proof

The ring $R=\ZZ[x]$ is an integral domain and $I\subseteq R$, so $I$ is torsionfree. Let $K=\operatorname{Frac}(R)$. Since $I$ contains the nonzero element $2$, one has
$$
K\otimes_R I\cong K,
$$
so
$$
\operatorname{rank}_R I=\dim_K(K\otimes_RI)=1.
$$

:::

:::

::: {.pf-step #s2}

Every nonzero cyclic submodule of a torsionfree $R$-module is isomorphic to $R$.

::: pf-proof

If $C=Rv$ is nonzero and torsionfree, the map
$$
R\to C,\qquad r\mapsto rv
$$
is surjective. Its kernel is $\operatorname{Ann}(v)$. Torsionfreeness and $v\ne0$ imply $\operatorname{Ann}(v)=0$, so $C\cong R$.

:::

:::

::: {.pf-step #s3}

If $I$ were a direct sum of nontrivial cyclic modules, then in fact $I$ would be cyclic.

::: pf-proof

Let $J$ be an index set and suppose
$$
I\cong\bigoplus_{j\in J}C_j
$$
with each $C_j$ nonzero and cyclic. Each $C_j$ is a submodule of the torsionfree module $I$, hence torsionfree, so $C_j\cong R$ by step [](#s2){.pf-ref}. Tensoring with $K$ commutes with direct sums, so
$$
K\otimes_R I\cong\bigoplus_{j\in J}K,
$$
and therefore
$$
\operatorname{rank}_R I=\dim_K(K\otimes_RI)=|J|.
$$
By step [](#s1){.pf-ref} this rank is $1$, so $J$ is a singleton and $I$ is cyclic.

:::

:::

::: {.pf-step #s4}

The ideal $I=(2,x)$ is not principal.

::: pf-proof

If $I=(f)$, then $f$ divides both $2$ and $x$ in the UFD $\ZZ[x]$. Any common divisor of $2$ and $x$ is a unit, so $(f)=R$. But $I$ is proper because
$$
R/I\cong\FF_2\ne0.
$$
This is a contradiction.

:::

:::

::: {.pf-step}

Hence
$$
\boxed{I\text{ is not a direct sum of nontrivial cyclic }R\text{-modules}}.
$$

::: pf-proof

By step [](#s3){.pf-ref} such a decomposition would make $I$ cyclic, contradicting step [](#s4){.pf-ref}.

:::

:::

:::

:::
