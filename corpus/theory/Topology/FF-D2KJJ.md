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
Then $\Tor^{\ZZ}_0(\ZZ/n, A)\cong A/nA$ and $\Tor^{\ZZ}_1(\ZZ/n, A)\cong A[n]$, both computed from the free resolution $0\to\ZZ\xrightarrow{n}\ZZ\to\ZZ/n\to0$ of $\ZZ/n\ZZ$: Weibel's computation for $R/rR$ with $r$ a nonzerodivisor in $R$, at $R=\ZZ$ and $r=n$, gives $\Tor^{\ZZ}_0(\ZZ/n,B)=B/nB$, $\Tor^{\ZZ}_1(\ZZ/n,B)={}_nB$ and $\Tor^{\ZZ}_k(\ZZ/n,B)=0$ for $k\geq2$ and every abelian group $B$ [@Wei94, Example 3.1.7], and the group ${}_nB$ of elements killed by $n$ is $B[n]$ [@Hat02, Proposition 3A.5(5)].
Also $\Tor^{\ZZ}_k(\ZZ, A) = 0$ for $k\geq 1$, because $\ZZ$ is torsion-free [@Wei94, Proposition 3.1.4], $\Tor^{\ZZ}_k(A, B) = 0$ for all abelian groups $A, B$ and $k\geq 2$ [@Wei94, Proposition 3.1.2(b)], $\Tor^{\ZZ}_1(A, B)\cong\Tor^{\ZZ}_1(B, A)$ [@Wei94, Theorem 2.7.2], and $\Tor^{\ZZ}_1(A, B) = 0$ whenever $A$ or $B$ is torsion-free [@Wei94, Corollary 3.1.5].
The values of $\Tor^{\ZZ}_0(V, W) = V\otimes_{\ZZ}W$ in the first table are the computations $\Tor^{\ZZ}_0(\ZZ/n,W)=W/nW$, where $\ZZ/m$ modulo $n\ZZ/m$ is $\ZZ/d$ and $\QQ=n\QQ$ for $n\geq1$, together with $\ZZ\otimes_{\ZZ}W\cong W$ [@AM18, Proposition 2.14(iv)] and $\QQ\otimes_{\ZZ}\QQ\cong\QQ$, the case $M=\QQ$ of $S^{-1}M\cong S^{-1}\ZZ\otimes_{\ZZ}M$ for $S=\ZZ\sm\theset0$ [@AM18, Proposition 3.5]:

| $V \otimes_{\ZZ} W$ | $W=\ZZ/m$ | $W=\ZZ$ | $W=\QQ$ |
| :-- | :-- | :-- | :-- |
| $V=\ZZ/n$ | $\ZZ/d$ | $\ZZ/n$ | $0$ |
| $V=\ZZ$ | $\ZZ/m$ | $\ZZ$ | $\QQ$ |
| $V=\QQ$ | $0$ | $\QQ$ | $\QQ$ |

and the values of $\Tor^{\ZZ}_1(V, W)$ in the second table are $\Tor^{\ZZ}_1(\ZZ/n,W)=W[n]$, which is $\ZZ/d$ at $W=\ZZ/m$ and $0$ at $W=\ZZ$ and $W=\QQ$, together with $\Tor^{\ZZ}_1(\ZZ,W) = \Tor^{\ZZ}_1(\QQ,W) = 0$ for the torsion-free $\ZZ$ and $\QQ$ [@Wei94, Corollary 3.1.5]:

| $\Tor^{\ZZ}_1(V, W)$ | $W=\ZZ/m$ | $W=\ZZ$ | $W=\QQ$ |
| :-- | :-- | :-- | :-- |
| $V=\ZZ/n$ | $\ZZ/d$ | $0$ | $0$ |
| $V=\ZZ$ | $0$ | $0$ | $0$ |
| $V=\QQ$ | $0$ | $0$ | $0$ |

All higher groups $\Tor^{\ZZ}_k$, $k\geq 2$, vanish.
:::
