---
schema: qual/card@1
id: FF-D2KJJ
kind: fact
title: Tor groups among $\ZZ/n$, $\ZZ$ and $\QQ$
slogan: 'Over $\ZZ$, $\Tor_1(\ZZ/n, \ZZ/m)\cong\ZZ/\gcd(m,n)$, $\Tor_1(A, B) = 0$ when $A$ or $B$ is torsion-free, and $\Tor_k = 0$ for $k\geq 2$.'
prompts:
- What are the groups $\Tor^{\ZZ}_*$ among $\ZZ/n$, $\ZZ$ and $\QQ$?
- What is $\Tor^{\ZZ}_*(\ZZ/n, A)$ for an abelian group $A$?
classification:
  areas:
  - topology
  topics:
  - Homological Algebra
relations: []
review: draft
---

::: {.fact}
Let $m, n\geq 1$ and $d\coloneqq\gcd(m,n)$.
For an abelian group $A$ let $A[n]\coloneqq\theset{a\in A \st na = 0}$.
Then $\Tor^{\ZZ}_0(\ZZ/n, A)\cong A/nA$ and $\Tor^{\ZZ}_1(\ZZ/n, A)\cong A[n]$ by the free resolution $0\to\ZZ\xrightarrow{n}\ZZ\to\ZZ/n\to0$ [@Hat02, Proposition 3A.5(5) and the definition of $\Tor_0$ following Lemma 3A.2].
Also $\Tor^{\ZZ}_k(\ZZ, A) = 0$ for $k\geq 1$, $\Tor^{\ZZ}_k(A, B) = 0$ for all abelian groups $A, B$ and $k\geq 2$, $\Tor^{\ZZ}_1(A, B)\cong\Tor^{\ZZ}_1(B, A)$, and $\Tor^{\ZZ}_1(A, B) = 0$ whenever $A$ or $B$ is torsion-free [@Hat02, Proposition 3A.5(1) and (3), and the definition of Tor following Lemma 3A.2].
The groups $\Tor^{\ZZ}_0(V, W) = V\otimes_{\ZZ}W$ are

| $V \otimes_{\ZZ} W$ | $W=\ZZ/m$ | $W=\ZZ$ | $W=\QQ$ |
| :-- | :-- | :-- | :-- |
| $V=\ZZ/n$ | $\ZZ/d$ | $\ZZ/n$ | $0$ |
| $V=\ZZ$ | $\ZZ/m$ | $\ZZ$ | $\QQ$ |
| $V=\QQ$ | $0$ | $\QQ$ | $\QQ$ |

and the groups $\Tor^{\ZZ}_1(V, W)$ are

| $\Tor^{\ZZ}_1(V, W)$ | $W=\ZZ/m$ | $W=\ZZ$ | $W=\QQ$ |
| :-- | :-- | :-- | :-- |
| $V=\ZZ/n$ | $\ZZ/d$ | $0$ | $0$ |
| $V=\ZZ$ | $0$ | $0$ | $0$ |
| $V=\QQ$ | $0$ | $0$ | $0$ |

All higher groups $\Tor^{\ZZ}_k$, $k\geq 2$, vanish.
:::
