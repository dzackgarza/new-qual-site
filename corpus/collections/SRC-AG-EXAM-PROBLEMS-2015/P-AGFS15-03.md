---
schema: qual/card@1
id: P-AGFS15-03
kind: problem
title: Finite subsets of quasi-projective varieties lie in affine opens
classification:
  areas: [algebraic-geometry]
  topics:
  - Quasi-Projective Varieties
  - Affine Varieties
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-12
  note: Checked against the retained Algebraic Geometry FS 15 exam-guidelines PDF dated August 12, 2015.
- event: solution-written
  by: gpt-5.6-sol
  date: 2026-09-13
- event: solution-reviewed
  by: gpt-5.6-sol
  date: 2026-09-13
  note: Verified the projective-closure argument, the finite-hyperplane avoidance step, and affineness of the resulting principal projective open.
---
::: {.problem}
Let $S$ be a finite set of points of a quasi-projective variety $X$.
Show that $S$ is contained in an affine open subset of $X$.
:::

::: {.solution}
Embed $X$ as a locally closed subvariety of some projective space and let $\overline X\subseteq\PP^N$ be its projective closure. Since $X$ is open in $\overline X$, put $Z\coloneqq\overline X\setminus X$.
We will find a homogeneous polynomial $F$ which vanishes on $Z$ and is nonzero at every point of $S$. Then $U\coloneqq\overline X\cap D_+(F)$ is the required affine open subset.

::: pf

::: pf-step

There is a homogeneous polynomial $F$ vanishing on $Z$ and on no point of $S$.

::: pf-proof

Write $S=\{p_1,\ldots,p_r\}$. For every $i$, the point $p_i$ does not lie in $Z$. Hence the homogeneous ideal $I(Z)$ is not contained in the homogeneous prime ideal $I(p_i)$ of the point $p_i$. Therefore there is a homogeneous polynomial $f_i\in I(Z)$ with $f_i(p_i)\ne0$.

Choose a degree $d\ge1$ at least as large as all $\deg f_i$. For each $i$, choose a linear form $\ell_i$ with $\ell_i(p_i)\ne0$, and replace $f_i$ by $g_i=f_i\ell_i^{\,d-\deg f_i}\in I(Z)_d$. Then $g_i(p_i)\ne0$. Thus, for each $i$, the condition $F(p_i)=0$ defines a proper linear subspace of the finite-dimensional vector space $I(Z)_d$.

Let $k$ be the algebraically closed base field of $X$, which is infinite. A finite union of proper linear subspaces of a finite-dimensional vector space over an infinite field cannot equal the whole space. Hence we may choose $F\in I(Z)_d$ outside all these evaluation kernels. Then $F\restrict_Z=0$ and $F(p_i)\ne0$ for every $i$.

:::

:::

::: pf-step

The principal open $U=\overline X\cap D_+(F)$ is affine, lies in $X$, and contains $S$.

::: pf-proof

Let $A$ be the homogeneous coordinate ring of $\overline X$, so that $\overline X=\Proj A$. Since $F$ is homogeneous of positive degree, $D_+(F)$ is an affine chart of $\Proj A$, with $(D_+(F),\OO_{\Proj A})\cong\Spec(A_F)_0$ [@Har77, Proposition II.2.5], so $U=\overline X\cap D_+(F)$ is affine.

Since $F$ vanishes on $Z$, no point of $Z$ belongs to $D_+(F)$. Hence $U\subseteq\overline X\setminus Z=X$. On the other hand, $F(p_i)\ne0$ for every $p_i\in S$, so $S\subseteq U$. Thus $U$ is an affine open subset of $X$ containing $S$.

:::

:::

:::

:::
