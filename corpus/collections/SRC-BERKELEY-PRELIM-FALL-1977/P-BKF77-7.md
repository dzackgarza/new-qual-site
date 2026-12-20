---
schema: qual/card@1
id: P-BKF77-7
kind: problem
title: $\int_{-\infty}^{\infty}\frac{dx}{1+x^{2n}}$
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
  note: "Evaluated the positive-half integral on a sector of angle pi/n with one enclosed pole and doubled by evenness."
---
::: {.problem}
Evaluate
$$
\int_{-\infty}^{\infty}\frac{dx}{1+x^{2n}},
$$
where $n$ is a positive integer.
:::

::: {.solution}

Set $I_n(R)=\int_0^R\frac{dx}{1+x^{2n}}$ for $R>0$ and $I_n=\int_0^\infty\frac{dx}{1+x^{2n}}$. Since the integrand is even, the required integral is $2I_n$.

::: pf

::: {.pf-step #s1}

The sector $0\le\arg z\le\pi/n$, $\abs{z}\le R$ with $R>1$ encloses exactly one pole of $F(z)=1/(1+z^{2n})$, the simple pole $\zeta=e^{i\pi/(2n)}$ with $\abs{\zeta}=1<R$; its residue is $\operatorname{Res}(F;\zeta)=-\zeta/(2n)$.

::: pf-proof

The poles of $F$ are the $2n$ roots of $-1$, namely the points $e^{i\pi(2k+1)/(2n)}$ for $k=0,\ldots,2n-1$. Exactly one of them, $\zeta=e^{i\pi/(2n)}$, has argument in the interval $[0,\pi/n]$ and modulus $\abs{\zeta}=1<R$, and none lies on either bounding ray. The pole is simple because $2n\zeta^{2n-1}\ne0$, and $\zeta^{2n}=-1$ gives $\zeta^{2n-1}=-\zeta^{-1}$; hence
$$
\operatorname{Res}(F;\zeta)=\frac{1}{2n\zeta^{2n-1}}=-\frac{\zeta}{2n}.
$$

:::

:::

::: {.pf-step #s2}

The two radial pieces contribute $(1-e^{i\pi/n})I_n(R)$ in total, and the arc's contribution tends to $0$ as $R\to\infty$.

::: pf-proof

The integral along the positive real radius is $I_n(R)$. On the upper radius $z=re^{i\pi/n}$ we have $z^{2n}=r^{2n}e^{2\pi i}=r^{2n}$, and since this radius is traversed from $R$ back to $0$, its contribution is $-e^{i\pi/n}I_n(R)$.

On the circular arc $\abs{z}=R$ we have $\abs{1+z^{2n}}\ge R^{2n}-1$. The arc has length $\pi R/n$, so its integral has absolute value at most $\frac{\pi R/n}{R^{2n}-1}$, which tends to $0$ as $R\to\infty$.

:::

:::

::: pf-step

The value of $\int_{-\infty}^{\infty}\frac{dx}{1+x^{2n}}$ is $\boxed{\frac{\pi}{n}\csc\left(\frac{\pi}{2n}\right)}$.

::: pf-proof

Letting $R\to\infty$ in the integral over the positively oriented boundary of the sector, with the residue of step [](#s1){.pf-ref} and the contributions of step [](#s2){.pf-ref}, gives
$$
\left(1-e^{i\pi/n}\right)I_n=2\pi i\left(-\frac{\zeta}{2n}\right)=-\frac{\pi i\zeta}{n}.
$$
Put $\theta=\frac{\pi}{2n}$ and $\zeta=e^{i\theta}$. Then
$$
\begin{aligned}
1-e^{i\pi/n}&=1-e^{2i\theta}\\
&=-2ie^{i\theta}\sin\theta\\
&=-2i\zeta\sin\theta.
\end{aligned}
$$
Therefore
$$
I_n=\frac{-\pi i\zeta/n}{-2i\zeta\sin\theta}=\frac{\pi}{2n}\csc\left(\frac{\pi}{2n}\right),
$$
and doubling gives the stated value.

:::

:::

:::

:::
