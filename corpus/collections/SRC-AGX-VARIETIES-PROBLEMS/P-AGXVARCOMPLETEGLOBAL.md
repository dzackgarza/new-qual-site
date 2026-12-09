---
schema: qual/card@1
id: P-AGXVARCOMPLETEGLOBAL
kind: problem
title: Global regular functions on a connected complete variety are constant
classification:
  areas:
  - algebraic-geometry
  topics:
  - Complete Varieties
  - Global Sections
  - Regular Functions
relations: []
review: draft
audit:
- event: source-checked
  by: chatgpt
  date: 2026-09-20
  note: >-
    Read the recorded Zaidenberg source. Its standing convention is that k is
    algebraically closed of characteristic zero, Remark 7.8 identifies complete
    varieties as the abstract analogue of projective varieties, and Exercise
    8.5 states that every regular function on a projective variety is constant.
- event: source-corrected
  by: chatgpt
  date: 2026-09-20
  note: >-
    Made the source's standing hypothesis on k explicit so the standalone
    statement has the field assumption needed for O_X(X)=k.
- event: solution-written
  by: chatgpt
  date: 2026-09-20
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-20
  note: >-
    Checked the closed-graph/closed-projection argument for the image in P^1,
    finiteness of a proper closed subset of P^1, connectedness of the image,
    and use of algebraic closedness to identify its unique closed point with
    an element of k.
---

::: {.problem}
Let $k$ be an algebraically closed field of characteristic zero.
Show that if $X$ is a connected complete $k$-variety, then $\OO_X(X)=k$, i.e. every global regular function is constant.
:::

::: {.solution}
Let $f\in\OO_X(X)$, regarded as a morphism $f\colon X\to\AA^1_k$, and let $j\colon\AA^1_k\hookrightarrow\PP^1_k$ be the open immersion.

::: pf

::: {.pf-step #image-is-closed}
The image $(j\circ f)(X)$ is closed in $\PP^1_k$.

::: pf-proof
Because $X$ is complete, the projection $\operatorname{pr}_2\colon X\times_k Y\to Y$ is a closed map for every $k$-variety $Y$; take $Y=\PP^1_k$. Since $\PP^1_k$ is separated, the graph $\Gamma_{j\circ f}\subseteq X\times_k\PP^1_k$ is closed, and $\operatorname{pr}_2(\Gamma_{j\circ f})=(j\circ f)(X)$. That image is therefore closed in $\PP^1_k$.
:::

:::

::: {.pf-step #image-is-finite}
The image $(j\circ f)(X)$ is finite.

::: pf-proof
By construction $(j\circ f)(X)\subseteq j(\AA^1_k)=\PP^1_k\sm\{\infty\}$, so the closed subset of step [](#image-is-closed){.pf-ref} is a proper closed subset of $\PP^1_k$. A proper closed subset of $\PP^1_k$ is finite: it lies in the zero locus of a nonzero homogeneous polynomial in two variables, and that zero locus has only finitely many points on $\PP^1_k$.
:::

:::

::: {.pf-step #image-is-single-point}
The image $(j\circ f)(X)$ is a single point.

::: pf-proof
A connected space is nonempty, so $X$ and hence its image $(j\circ f)(X)$ are nonempty. The image of a connected space under a continuous map is connected. By step [](#image-is-finite){.pf-ref} it is a finite union of closed points of $\PP^1_k$, and those are $k$-rational because $k$ is algebraically closed. A finite union of closed points carries the discrete topology, and a nonempty connected finite discrete space has exactly one point. Hence $(j\circ f)(X)=\{a\}$ for some $a\in\AA^1(k)=k$.
:::

:::

::: {.pf-step #f-is-constant}
Every $f\in\OO_X(X)$ is the constant function $a$ of step [](#image-is-single-point){.pf-ref}.

::: pf-proof
The open immersion $j$ is injective on points, so $(j\circ f)(X)=\{a\}$ gives $f(X)=\{a\}\subseteq\AA^1_k$: the image of every point of $X$ under $f$ is the point $a$.

That is a statement about points, not yet the equality $f=a$ of sections of $\OO_X$. The passage from one to the other uses that $X$ is reduced. On an affine chart $\Spec A$ the algebra $A$ is a reduced $k$-algebra of finite type, so its nilradical is zero and equals the intersection of its maximal ideals, and the closed points of the chart are those maximal ideals. The section $(f-a)|_{\Spec A}$ lies in every maximal ideal, hence is zero. The affine charts cover $X$, so $f-a=0$ and $f=a$.
:::

:::

::: {.pf-step}
Consequently $\boxed{\OO_X(X)=k}$.

::: pf-proof
Constant functions give the inclusion $k\hookrightarrow\OO_X(X)$, and step [](#f-is-constant){.pf-ref} shows that every global regular function lies in its image. Hence the inclusion is an equality.
:::

:::

:::

:::
