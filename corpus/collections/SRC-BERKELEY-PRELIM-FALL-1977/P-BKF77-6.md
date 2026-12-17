---
schema: qual/card@1
id: P-BKF77-6
kind: problem
title: Harmonic conjugate of $x^3-3xy^2$
classification:
  areas:
  - prelim
  topics:
  - Complex Analysis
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
  note: "Verified harmonicity directly and integrated the Cauchy--Riemann equations to obtain the harmonic conjugate."
---
::: {.problem}
Let $u:\RR^2\to\RR$ be defined by
$$
u(x,y)=x^3-3xy^2.
$$
Show that $u$ is harmonic and find $v:\RR^2\to\RR$ such that
$$
f(x+iy)=u(x,y)+iv(x,y)
$$
is analytic.
:::

::: {.solution}

::: pf

::: pf-step

The function $u(x,y)=x^3-3xy^2$ is harmonic on $\RR^2$.

::: pf-proof

We have
$$
u_x=3x^2-3y^2,\qquad u_y=-6xy.
$$
Therefore
$$
u_{xx}=6x,\qquad u_{yy}=-6x.
$$
Hence $u_{xx}+u_{yy}=0$ everywhere on $\RR^2$, so $u$ is harmonic.

:::

:::

::: {.pf-step #s2}

Every harmonic conjugate of $u$ has the form $\boxed{v(x,y)=3x^2y-y^3+C}$ with $C\in\RR$.

::: pf-proof

For $f=u+iv$ to be analytic, the Cauchy--Riemann equations require
$$
v_y=u_x=3x^2-3y^2,\qquad v_x=-u_y=6xy.
$$
Integrating the first equation with respect to $y$ gives $v(x,y)=3x^2y-y^3+\phi(x)$ for some differentiable function $\phi$. Differentiating with respect to $x$, $v_x=6xy+\phi'(x)$. Comparing with the second Cauchy--Riemann equation yields $\phi'(x)=0$. Thus $\phi$ is constant, so every harmonic conjugate has the stated form.

:::

:::

::: pf-step

The analytic functions with real part $u$ are $f(z)=z^3+iC$ for $C\in\RR$.

::: pf-proof

Every analytic $f$ with real part $u$ has imaginary part a harmonic conjugate of $u$, which step [](#s2){.pf-ref} puts in the form $v(x,y)=3x^2y-y^3+C$. Since $(x+iy)^3=x^3-3xy^2+i(3x^2y-y^3)$, this gives $f(z)=u(x,y)+iv(x,y)=z^3+iC$. Conversely $z^3+iC$ is a polynomial in $z$, hence analytic, with real part $u$.

:::

:::

:::

:::
