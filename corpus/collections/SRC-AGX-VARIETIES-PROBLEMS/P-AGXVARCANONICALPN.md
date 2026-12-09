---
schema: qual/card@1
id: P-AGXVARCANONICALPN
kind: problem
title: The canonical bundle of projective space
classification:
  areas:
  - algebraic-geometry
  topics:
  - Canonical Bundle
  - Line Bundles
  - Projective Space
relations: []
review: draft
audit:
- event: source-checked
  by: chatgpt
  date: 2026-09-20
  note: >-
    Read Exercise 20.3 in the recorded Zaidenberg problem-list PDF. The
    source states K_{P^n} ~ -(n+1)H; the current card's O(n-1) statement was
    a transcription error.
- event: source-corrected
  by: chatgpt
  date: 2026-09-20
  note: >-
    Replaced the false O(n-1) statement by the source's canonical-divisor
    formula K_{P^n} ~ -(n+1)H, equivalently omega_{P^n} ~= O(-n-1).
- event: solution-written
  by: chatgpt
  date: 2026-09-20
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-20
  note: >-
    Checked the Euler sequence, determinant computation, and conversion from
    the canonical line bundle to the canonical divisor class.
---

::: {.problem}
Show that the canonical divisor of $\PP^n$ satisfies $K_{\PP^n}\sim-(n+1)H$, where $H\subseteq\PP^n$ is a hyperplane.
:::

::: {.solution}
Let $k$ be a field; every projective space below is over $k$.

::: pf

::: {.pf-step #euler-sequence}
The Euler sequence on $\PP^n$ is the short exact sequence
$$
0\longrightarrow\OO_{\PP^n}\longrightarrow\OO_{\PP^n}(1)^{\oplus(n+1)}\longrightarrow T_{\PP^n}\longrightarrow0.
$$

::: pf-proof
This is [[T-MODEULER]] for $\PP^n$ over $k$, dualized: that card states the Euler sequence for the cotangent sheaf $\Omega^1_{\PP^n/k}$ and records the dual sequence, with $T_{\PP^n}$ in place of $\Omega^1_{\PP^n/k}$, in its remark. All three terms are locally free, so dualizing preserves short exactness.
:::

:::

::: {.pf-step #determinant-tangent-bundle}
$\det T_{\PP^n}\cong\OO_{\PP^n}(n+1)$.

::: pf-proof
For a short exact sequence of locally free sheaves on $\PP^n$,
$$
0\longrightarrow\mce'\longrightarrow\mce\longrightarrow\mce''\longrightarrow0,
$$
a local basis of $\mce'$ followed by lifts of a local basis of $\mce''$ is a local basis of $\mce$, so the top exterior power is the product: $\det\mce\cong\det\mce'\tensor_{\OO_{\PP^n}}\det\mce''$. For the Euler sequence of step [](#euler-sequence){.pf-ref} this gives $\det(\OO_{\PP^n}(1)^{\oplus(n+1)})\cong\det\OO_{\PP^n}\tensor_{\OO_{\PP^n}}\det T_{\PP^n}$. The left side is $\OO_{\PP^n}(n+1)$, the determinant of a direct sum of $n+1$ copies of a line bundle being its $(n+1)$-fold tensor power, and $\det\OO_{\PP^n}\cong\OO_{\PP^n}$, so $\det T_{\PP^n}\cong\OO_{\PP^n}(n+1)$.
:::

:::

::: {.pf-step #canonical-bundle-op-n-1}
$\boxed{\omega_{\PP^n}\cong\OO_{\PP^n}(-n-1)}$.

::: pf-proof
The variety $\PP^n$ is smooth of dimension $n$ over $k$, and $\Omega^1_{\PP^n}\cong\dualof{T_{\PP^n}}$. Since $\omega_{\PP^n}\coloneqq\det\Omega^1_{\PP^n}$, this gives $\omega_{\PP^n}\cong\dualof{\det T_{\PP^n}}$, which by step [](#determinant-tangent-bundle){.pf-ref} is $\dualof{\OO_{\PP^n}(n+1)}\cong\OO_{\PP^n}(-n-1)$.
:::

:::

::: {.pf-step}
$\boxed{K_{\PP^n}\sim-(n+1)H}$.

::: pf-proof
A hyperplane $H$ is the zero divisor of a nonzero linear form, a section of $\OO_{\PP^n}(1)$, so $\OO_{\PP^n}(H)\cong\OO_{\PP^n}(1)$ ([[PR-DIVLB]]). Hence $\OO_{\PP^n}(-(n+1)H)\cong\OO_{\PP^n}(-n-1)$, which is $\omega_{\PP^n}$ by step [](#canonical-bundle-op-n-1){.pf-ref}. A divisor class on $\PP^n$ is determined by its invertible sheaf ([[PR-DIVLB]]), so the canonical divisor class is $K_{\PP^n}\sim-(n+1)H$.
:::

:::

:::

:::
