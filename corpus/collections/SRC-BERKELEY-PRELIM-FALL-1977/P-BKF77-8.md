---
schema: qual/card@1
id: P-BKF77-8
kind: problem
title: Second-order ODE with initial conditions
classification:
  areas:
    - prelim
  topics:
    - Ordinary Differential Equations
relations: []
review: draft
audit:
  - event: source-checked
    by: gpt-5.6-sol
    date: 2026-09-11
  - event: solution-written
    by: chatgpt
    date: 2026-09-11
  - event: solution-reviewed
    by: chatgpt
    date: 2026-09-11
    note: "Solved the repeated-root homogeneous equation, found a trigonometric particular solution, and imposed both initial conditions."
---
::: {.problem}
Find all solutions of
$$
x''-2x'+x=\sin t
$$
subject to $x(0)=1$ and $x'(0)=0$.
:::

::: {.solution}

::: pf

::: {.pf-step #s1}

The general solution of $x''-2x'+x=0$ is $x_h(t)=(C_1+C_2t)e^t$.

::: pf-proof

The characteristic polynomial is $r^2-2r+1=(r-1)^2$, so $r=1$ is a double root and the general solution is $(C_1+C_2t)e^t$.

:::

:::

::: {.pf-step #s2}

$x_p(t)=\frac12\cos t$ is a particular solution of $x''-2x'+x=\sin t$.

::: pf-proof

Try $u(t)=a\sin t+b\cos t$. Then
$$
u'(t)=a\cos t-b\sin t,\qquad u''(t)=-a\sin t-b\cos t.
$$
Therefore
$$
u''-2u'+u=2b\sin t-2a\cos t.
$$
To make this equal to $\sin t$, take $a=0$ and $b=\frac12$, so $u(t)=\frac12\cos t$ is the particular solution $x_p$.

:::

:::

::: pf-step

The unique solution with $x(0)=1$ and $x'(0)=0$ is $x(t)=\boxed{\frac{(1-t)e^t+\cos t}{2}}$.

::: pf-proof

Every solution of $x''-2x'+x=\sin t$ differs from the particular solution $x_p$ of step [](#s2){.pf-ref} by a solution of the homogeneous equation, which by step [](#s1){.pf-ref} is $(C_1+C_2t)e^t$; hence the general solution is $x(t)=(C_1+C_2t)e^t+\frac12\cos t$. The condition $x(0)=1$ gives $C_1+\frac12=1$, so $C_1=\frac12$. Differentiating, $x'(t)=(C_1+C_2+C_2t)e^t-\frac12\sin t$, so $x'(0)=0$ gives $C_1+C_2=0$ and $C_2=-\frac12$. No other pair of constants satisfies both conditions, so this is the only solution.

:::

:::

:::

:::
