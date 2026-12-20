---
schema: qual/card@1
id: P-AGXVARCOORDDOMAIN
kind: problem
title: When the coordinate ring $k[X]$ is an integral domain
classification:
  areas:
  - algebraic-geometry
  topics:
  - Coordinate Rings
  - Integral Domains
  - Irreducibility
relations: []
review: draft
---

::: {.problem}
When is the coordinate ring $k[X]$ a domain?
:::

::: {.solution}
Let $k$ be algebraically closed and let $X\subseteq\AA^n$ be closed; write $k[X]\coloneqq k[x_1,\ldots,x_n]/I(X)$.

::: pf

::: {.pf-step #s1-1}
$k[X]$ is an integral domain if and only if $I(X)$ is a prime ideal.

::: pf-proof
For any commutative ring $R$ and ideal $I\subseteq R$, the quotient $R/I$ is an integral domain exactly when $I$ is prime. Applying this with $R=k[x_1,\ldots,x_n]$ and $I=I(X)$ gives the claim.
:::

:::

::: {.pf-step #s1-2}
$I(X)$ is prime if and only if $X$ is irreducible.

::: pf-proof
This is the affine irreducibility criterion of [[PR-7OT2Z]], which is stated over an algebraically closed field and for radical ideals: a closed set is irreducible exactly when its defining radical ideal is prime. The ideal $I(X)$ is radical, so the criterion applies.
:::

:::

::: {.pf-step}
Therefore $\boxed{k[X]\text{ is an integral domain}\iff X\text{ is irreducible}}$.

::: pf-proof
Combine step [](#s1-1){.pf-ref} with step [](#s1-2){.pf-ref}.
:::

:::

:::

:::
