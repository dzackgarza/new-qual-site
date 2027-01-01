---
schema: qual/card@1
id: D-CRVGON
kind: definition
title: Linear series $g^r_d$, and the gonality of a curve
classification:
  areas:
  - algebraic-geometry
  topics:
  - Linear Systems
  - Gonality
  - Curves
relations:
- kind: uses
  target: T-MWDVL
review: draft
prompts:
- What does the notation $g^r_d$ mean?
- What is the gonality of a curve?
- Which curves are trigonal?
---

::: {.definition}
Let $C$ be a smooth projective integral curve of genus $g$ over an algebraically closed field.
A \dfn{$g^r_d$} on $C$ is a linear system of degree $d$ and projective dimension $r$: a subspace $V \subseteq H^0(\OO_C(D))$ with $\deg D = d$ and $\dim \PP V = r$, in the classical language of linear systems whose dimension is $\dim V - 1$ [@Har77, Section II.7].
The \dfn{gonality} of $C$ is the least degree of a nonconstant morphism $C\to\PP^1$, equivalently the least $d$ for which $C$ carries a $g^1_d$.
The curve $C$ is \dfn{trigonal} if its gonality is $3$.
:::

::: {.proposition title="Existence of pencils and equivalence of definitions"}
For a point $P\in C$, Riemann--Roch gives $\ell((g+1)P)\ge2$ [@Har77, Theorem IV.1.3], hence $C$ carries a $g^1_{g+1}$.
A pencil of degree $d$ has a base divisor $B$; removing $B$ gives a base-point-free pencil of degree $d-\deg B$ defining a nonconstant morphism to $\PP^1$ [@Har77, Remark II.7.8.1].
Conversely a nonconstant morphism to $\PP^1$ of degree $e$ pulls back the two-dimensional space of sections of $\OO_{\PP^1}(1)$ to a base-point-free $g^1_e$.
Thus both minima in the definition exist and agree.
Adding base points produces a $g^1_d$ for each $d\ge g+1$.
:::

::: {.proposition title="Gonality values and bounds"}
The gonality is at most $g+1$ by the preceding existence assertion [@Har77, Exercise IV.1.6].
Gonality $1$ means $C \cong \PP^1$.
For genus at least $2$, gonality $2$ means $C$ is hyperelliptic, in the sense of [@Har77, Exercise IV.1.7]: a finite morphism $C\to\PP^1$ of degree $2$; a curve of genus $1$ has gonality $2$ and a curve of genus $0$ has gonality $1$, by Riemann--Roch [@Har77, Theorem IV.1.3].
The sharper bound on gonality is Brill--Noether theory and is stated with its own hypotheses on [[D-CRVBRILLNOETHER]]; it is not asserted here.
:::

::: {.remark}
A base-point-free $g^r_d$ determines a morphism $\phi\colon C\to\PP^r$ with $\deg\phi^*\OO(1)=d$ [@Har77, Remark II.7.8.1]; for $r=1$ this is a map $C\to\PP^1$ of degree $d$.
The canonical system on a curve of genus $g\ge2$ is a $g^{g-1}_{2g-2}$.

A nonhyperelliptic curve of genus $3$ is a plane quartic, and for each of its points $p$ the system $\abs{K-p}$ is a $g^1_3$ [@Har77, Example IV.5.2.1].
A nonhyperelliptic curve of genus $4$ lies on a quadric surface, whose rulings cut $g^1_3$'s, one of them when the quadric is a cone [@Har77, Example IV.5.2.2] ([[FE-CRVLOWG]]).
In particular every nonhyperelliptic curve of genus $3$ or $4$ is trigonal.
:::
