---
schema: qual/card@1
id: P-AZOFF-A03
kind: problem
title: A differentiable function with discontinuous derivative
classification:
  areas: [real-analysis]
  topics:
  - Differentiation
  - Counterexamples
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Compactness, connectedness, and functions of one real variable, Problem 3, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Verified directly that the piecewise function x^2 sin(1/x^2), extended by
    0 at the origin, is differentiable at 0 with derivative 0. Away from 0
    its derivative is explicit, and along x_n=(2 pi n)^(-1/2) the derivative
    tends to negative infinity, proving discontinuity at 0. The source
    compilation contains no worked solution for this problem.
---

::: {.problem}
Give an example of a function $f:\RR\to\RR$ that is differentiable everywhere but whose derivative $f'$ is not continuous at $0$.
:::

::: {.solution}
Define
$$
f\qty{x}=
\begin{cases}
x^2\sin\qty{1/x^2},&x\neq0,\\
0,&x=0.
\end{cases}
$$

::: pf

::: {.pf-step #s1}

The function $f$ is differentiable at every $x\neq0$, with
$f'\qty{x}=2x\sin\qty{1/x^2}-\frac{2}{x}\cos\qty{1/x^2}$.

::: pf-proof

On $\RR\sm\theset{0}$, the function is a product and composition of differentiable
functions. The product and chain rules give
$$
\begin{aligned}
f'\qty{x}
&=
2x\sin\qty{1/x^2}
+
x^2\cos\qty{1/x^2}\qty{-\frac{2}{x^3}}\\
&=
2x\sin\qty{1/x^2}
-
\frac{2}{x}\cos\qty{1/x^2}.
\end{aligned}
$$

:::

:::

::: {.pf-step #s2}

The function $f$ is differentiable at $0$, and $f'\qty{0}=0$.

::: pf-proof

By the definition of the derivative,
$\frac{f\qty{h}-f\qty{0}}{h}=h\sin\qty{1/h^2}$ for $h\neq0$. Since
$\abs{h\sin\qty{1/h^2}}\leq\abs h\longrightarrow0$, we obtain
$f'\qty{0}=\lim_{h\to0}\frac{f\qty{h}-f\qty{0}}h=0$.

:::

:::

::: {.pf-step #s3}

The derivative $f'$ is not continuous at $0$.

::: pf-proof

For $n\geq1$, put $x_n=\frac{1}{\sqrt{2\pi n}}$. Then $x_n\to0$ and
$\frac{1}{x_n^2}=2\pi n$. By step [](#s1){.pf-ref},
$$
\begin{aligned}
f'\qty{x_n}
&=
2x_n\sin\qty{2\pi n}
-
\frac{2}{x_n}\cos\qty{2\pi n}\\
&=
-\frac{2}{x_n}.
\end{aligned}
$$
Thus $f'\qty{x_n}\longrightarrow-\infty$, whereas step [](#s2){.pf-ref} gives $f'\qty{0}=0$. Hence $f'\qty{x_n}$ does not converge to
$f'\qty{0}$, so $f'$ is not continuous at $0$.

:::

:::

::: {.pf-step}

The function $f$ is everywhere differentiable, and its derivative is discontinuous at $0$.

::: pf-proof

Steps [](#s1){.pf-ref} and [](#s2){.pf-ref} prove differentiability on all of $\RR$, and step [](#s3){.pf-ref} proves
the required discontinuity.

:::

:::

:::

:::
