---
schema: qual/card@1
id: P-AGXVARCURVEPROPERISO
kind: problem
title: Birational morphisms between smooth projective curves are isomorphisms
classification:
  areas:
  - algebraic-geometry
  topics:
  - Curves
  - Properness
  - Isomorphisms
relations: []
review: draft
audit:
- event: source-checked
  by: chatgpt
  date: 2026-09-20
  note: >-
    Read Zaidenberg Theorem 8.6 and Exercise 8.7 in the recorded source.
    Exercise 8.7 asks for birational morphisms between smooth projective
    curves, not arbitrary proper morphisms.
- event: source-corrected
  by: chatgpt
  date: 2026-09-20
  note: >-
    Replaced the false imported proper-morphism statement by the source's
    birational-morphism statement and retitled the card accordingly.
- event: solution-written
  by: chatgpt
  date: 2026-09-20
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-20
  note: >-
    Checked normality of smooth curves, the Zariski-main connected-fiber
    argument, exclusion of positive-dimensional fibers, proper quasi-finite
    implies finite, and the affine proof that a finite birational morphism to
    a normal variety is an isomorphism.
---

::: {.problem}
Let $X$ and $Y$ be smooth projective curves over $\CC$. Show that every
birational morphism $f\colon X\longrightarrow Y$ is an isomorphism.
:::

::: {.solution}

::: pf

::: {.pf-step #x-y-normal}
Both $X$ and $Y$ are normal.

::: pf-proof
A variety smooth over $\CC$ is regular, since smoothness of $X\to\Spec\CC$ of
relative dimension $n$ means that every geometric fibre, here $X$ itself, is a
regular scheme ([[D-MORSM|smooth morphisms]], criterion 4), and a regular local
ring is normal ([[D-QJ5M9|normal domains and schemes]]). Hence $X$ and $Y$ are
normal.
:::

:::

::: {.pf-step #f-is-surjective-with-singleton-fibres}
The morphism $f$ is surjective, and every fibre of $f$ is a single point.

::: pf-proof
Since $f$ is birational it is dominant, and since $X$ and $Y$ are projective it
is proper, so its image is a closed and dense subset of the irreducible curve
$Y$; hence $f$ is surjective, and every fibre is nonempty.

By [[T-MORZMT|Zariski's main theorem]], applied to the birational projective
morphism $f\colon X\to Y$ with $Y$ normal (step [](#x-y-normal){.pf-ref}), every
fibre of $f$ is connected, and a fibre which is not a single point has positive
dimension.

Suppose that some fibre had positive dimension. A fibre is a closed subset of
$X$, and $X$ is an irreducible curve of dimension $1$, so every proper closed
subset of $X$ has dimension $0$; a positive-dimensional fibre is therefore $X$,
and then $f$ is constant, contradicting birationality. Hence no fibre has positive dimension,
and every fibre, being nonempty, is a single point.
:::

:::

::: {.pf-step #f-is-finite}
The morphism $f$ is finite.

::: pf-proof
Since $X$ and $Y$ are projective, $f$ is proper and of finite type. By step
[](#f-is-surjective-with-singleton-fibres){.pf-ref} all fibres are finite, so $f$
is quasi-finite, and a proper quasi-finite morphism is finite
([[PR-MORFINCHAR|finite morphisms as proper quasi-finite morphisms]]). Hence $f$
is finite.
:::

:::

::: {.pf-step #finite-birational-isomorphism}
A finite birational morphism onto the normal variety $Y$ is an isomorphism.

::: pf-proof
Let $V=\Spec A\subseteq Y$ be affine. Since $f$ is finite (step
[](#f-is-finite){.pf-ref}), $f^{-1}(V)=\Spec B$ for a finite $A$-algebra $B$.

Birationality identifies the function fields $K(X)\cong K(Y)=K$, and under this
identification the inclusion induced by $f$ places $A\subseteq B\subseteq K$,
with $B$ integral over $A$ because $B$ is finite over $A$. By step
[](#x-y-normal){.pf-ref}, $Y$ is normal, so $A$ is integrally closed in its
fraction field $K$ ([[D-DEFINTCL|integrally closed domains]]). Therefore
$B\subseteq A$, and together with $A\subseteq B$ this gives $A=B$.

Thus $f^{-1}(V)\to V$ is an isomorphism for every affine open $V\subseteq Y$,
and these local isomorphisms show that $f$ is an isomorphism.
:::

:::

::: {.pf-step}
$f$ is an isomorphism.

::: pf-proof
The morphism $f$ is finite by step [](#f-is-finite){.pf-ref} and birational by
hypothesis, so step [](#finite-birational-isomorphism){.pf-ref} applies.
:::

:::

:::

:::
