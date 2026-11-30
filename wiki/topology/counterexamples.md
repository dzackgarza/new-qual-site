---
title: Counterexamples
order: 9
topics:
- Counterexamples
---

# Counterexamples

For each statement that fails without a hypothesis, the space or map that witnesses the failure.

## Point-set

::: {.example title="A compact subset need not be closed"}
In the line with two origins, $[-1,1]$ together with one of the two origins is compact and is not closed, since the other origin lies in its closure.
In a [[D-ZFRV4|Hausdorff space]], every [[D-EILKJ|compact]] subset is closed.

:::

::: {.example title="A closed and bounded set need not be compact"}
The closed unit ball of an infinite-dimensional Hilbert space is closed, bounded and complete, and it is not compact: an orthonormal sequence has $\norm{e_n-e_m}=\sqrt2$ for $n\neq m$, so finitely many balls of radius $\tfrac12$ do not cover the ball, which is therefore not totally bounded, while a compact metric space is complete and totally bounded ([[T-HH3YP]]).
Closed and bounded subsets of $\RR^n$ are compact [@Mun00, Theorem 27.3].

:::

::: {.example title="A continuous image of a closed set need not be closed"}
The projection $\RR^2\to\RR$, $(x,y)\mapsto x$, sends the closed hyperbola $\theset{xy=1}$ onto $\RR\sm\theset0$, which is not closed.
Continuous images of compact sets are compact, and continuous images of connected sets are connected.

:::

::: {.example title="A quotient of a Hausdorff space need not be Hausdorff"}
The line with two origins is the quotient of two copies of $\RR$ obtained by identifying $x$ in the first copy with $x$ in the second for every $x\neq 0$.
Each copy of $\RR$ is Hausdorff, and the two origins have no disjoint neighborhoods in the quotient.

:::

::: {.example title="A connected space need not be path connected"}
The topologist's sine curve $\theset{(x,\sin(1/x)) \st 0<x\leq 1}\union \theset{0}\times[-1,1]$ is [[D-YO6NZ|connected]] and not [[D-X73EB|path connected]] [@Mun00, §24, Example 7].
It is also not [[D-GYBZ2|locally connected]] [@Mun00, §25, Example 3].

:::

::: {.example title="A product of connected spaces need not be connected in the box topology"}
$\RR^\omega$ is connected in the product topology and not connected in the box topology: the set of bounded sequences is open and closed in the box topology.
An arbitrary product of connected spaces is connected in the [[D-C5THN|product topology]] [@Mun00, Theorem 23.6 and the paragraph following it].

:::

::: {.example title="Completeness is not a topological property"}
$(0,1)$ and $\RR$ with their standard metrics are homeomorphic, $\RR$ is complete, and $(0,1)$ is not.

:::

## Fundamental group and covering spaces

::: {.example title="The fundamental group does not determine the homotopy type"}
$S^1\vee S^2$ and $S^1$ both have fundamental group $\ZZ$, and $H_2(S^1\vee S^2)\cong\ZZ$ while $H_2(S^1)=0$.

:::

::: {.example title="A simply connected space need not be contractible"}
$S^2$ is [[D-GFM35|simply connected]], and $H_2(S^2)\cong\ZZ$ shows that it is not [[D-K43GA|contractible]].

:::

::: {.example title="A space need not have a universal cover"}
The Hawaiian earring is Hatcher's shrinking wedge of circles [@Hat02, Example 1.25]; it is path connected and locally path connected, and it is not [[D-EPQ54|semilocally simply connected]] [@Hat02, §1.3], so it has no [[D-BX3WD|universal cover]].
The [[T-1C38C|classification of covering spaces]] therefore does not apply to it: no covering space of the Hawaiian earring corresponds to the trivial subgroup.

:::

## Homology

::: {.example title="Homology does not determine the homeomorphism type"}
The Poincaré homology sphere $P$ has the homology of $S^3$ by definition, and its universal cover is $S^3$ with $\abs{\pi_1(P)}=120$ [[P-TOPS25H]], so it is not homeomorphic to $S^3$.

:::

::: {.example title="Homology does not determine the fundamental group"}
For path-connected $X$, the [[T-GL7E6|Hurewicz theorem]] identifies $H_1(X)$ with the abelianization of $\pi_1(X)$.
The Poincaré homology sphere $P$ has $\abs{\pi_1(P)}=120$ [[P-TOPS25H]], while $\pi_1(S^3)=1$; nevertheless $H_1(P) = 0 = H_1(S^3)$.

:::

::: {.example title="A homology isomorphism need not be a homotopy equivalence"}
Collapsing the complement of an open $3$-ball in the Poincaré homology sphere $P$ gives a map $P\to S^3$ of degree $1$, which induces isomorphisms on all homology groups.
It is not a homotopy equivalence, since $\pi_1(P)\neq 1$.
None of this contradicts Whitehead's theorem: its homology form [@Hat02, Corollary 4.33] needs both complexes simply connected, so $\pi_1$ is what decides this example.

:::

::: {.example title="Singular homology does not commute with infinite products"}
Let $X=\prod_{n\geq 1}\theset{0,1}$ be a countable product of two-point discrete spaces, the Cantor set.
Its path components are its points, so $H_0(X)$ is free abelian of uncountable rank, whereas $\prod_{n\geq1} H_0(\theset{0,1}) \cong \prod_{n\geq 1}\ZZ^2$ is not free abelian: a direct product of free abelian groups need not be free [@Hun74, §II.1, Exercise 5, p. 75].
The coproduct statement does hold: reduced homology sends a wedge sum of good pointed spaces to the direct sum of their reduced homology groups, the wedge sum being the coproduct among pointed spaces [[PR-B6BB2]].

::: {.remark title="Why this product is not free abelian"}
Interleaving coordinates identifies $Q=\prod_{n\geq1}\ZZ^2$ with $\prod_{n\geq1}\ZZ$. Suppose $Q$ has a basis. The coordinate inclusions of the factors require only a countable subset $H$ of that basis. Then $Q/H$ is free on the complementary basis elements and $D=\bigoplus_{n\geq1}\ZZ^2$ is contained in $H$.

For $\varepsilon\in\{0,1\}^{\NN}$, let $x^\varepsilon\in Q$ have $(2^n\varepsilon_n,0)$ in its $n$-th factor. These elements form an uncountable family, so choose one $x=x^\varepsilon$ outside the countable group $H$. For each $k\geq1$, let $y_k$ vanish in degrees $n<k$ and equal $(2^{n-k}\varepsilon_n,0)$ in degrees $n\geq k$. Then $x-2^ky_k$ belongs to $D\subseteq H$, so $x+H$ is a nonzero element of $Q/H$ divisible by every power of $2$. In a free abelian group, a nonzero basis coefficient divided by every power of $2$ is impossible. Thus $Q$ has no basis.
:::

:::

## Manifolds

::: {.example title="A closed manifold need not have top homology $\ZZ$"}
For a connected closed $n$-manifold, [[PR-LR35S|the top homology is $\ZZ$ exactly when the manifold is orientable]].
The Klein bottle is non-orientable and has $H_2=0$, while the torus has $H_2\cong\ZZ$.

:::

::: {.example title="Homotopy equivalent manifolds need not be homeomorphic"}
The [[D-UI3FE|lens spaces]] $L_7(1)$ and $L_7(2)$ are homotopy equivalent closed $3$-manifolds that are not homeomorphic [@Hat02, Example 2.43].

:::
