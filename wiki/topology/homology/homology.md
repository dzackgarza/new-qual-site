---
title: Homology theory and computations
order: 230
topics:
- Cohomology
- Cohomology Ring
- Cup Product
- Künneth Formula
- Poincaré Duality

---

# Homology theory and computations

## Chains and cochains

A singular $n$-chain is a finite formal sum of maps $\Delta^n\to X$ with integer coefficients; the chain groups are free abelian on the singular simplices, and the boundary operator is what carries the combinatorics of a simplex into the algebra.

[[D-M3Y6X]]

A cochain is a homomorphism out of a chain group, so the two are dual and every statement about chains has a cochain form with the arrows reversed.

[[D-R6LA3]]

## Basic properties

[[FF-2Q7RD]]

[[PR-B6BB2]]

::: {.example title="Wedges of spheres"}
For $n\geq 1$ and $k\geq 1$,
$$
H_{n}\qty{\bigvee^{k} S^n} \cong \ZZ^k
$$
by additivity of reduced homology over a wedge [[PR-B6BB2]], with $\tilde H_n(S^n)\cong\ZZ$.

:::

[[FF-UBJ3S]]

[[T-FBMYQ]]

A cohomology ring separates spaces that their cohomology groups do not, because the ring carries the cup product and the groups do not.

::: {.example title="The cup product distinguishes the torus from a wedge"}
$T^2$ and $S^2 \vee S^1 \vee S^1$ have isomorphic cohomology groups, and they are not homotopy equivalent: the cup product of the two degree-$1$ generators is nonzero for $T^2$ and zero for the wedge, whose reduced cohomology ring is a product ring ([[D-B2JER|cup product]]) [@Hat02, §3.2].
:::

## Computed homology groups

::: {.example title="Spheres"}
For $n\geq 1$,
$$
H_{i}(S^n) = 
\begin{cases}
\ZZ & i = 0, n
\\
0 & \text{else}.
\end{cases}
$$
The reduced groups are [@Hat02, Corollary 2.14], and $S^n$ is path connected.

:::

### Real projective spaces

[[FF-SYCKI]]

[[FF-MJEUU]]

[[FF-7LLAF]]

### Complex projective spaces

[[FF-NEJ3S]]

### Surfaces

[[FF-QOQ2K]]

## Mayer--Vietoris

::: {.fact title="Splitting over a free quotient"}
Since $\ZZ^m$ is free, every exact sequence of abelian groups $0\to\ZZ^n\to B\to\ZZ^m\to 0$ splits by the [[D-SIUWU|splitting lemma]], so $B\cong \ZZ^{n}\oplus \ZZ^m$ [@Hat02, §2.2].
:::

[[D-FAIJX]]

::: {.example title="Homology of a connected sum"}
For connected closed $n$-manifolds $M$ and $N$, $M\# N = (M\sm D)\union_{S^{n-1}} (N\sm D')$ for open $n$-balls $D\subseteq M$ and $D'\subseteq N$.
The Mayer--Vietoris sequence for open neighborhoods of the two pieces, which deformation retract onto them and meet in a neighborhood of $S^{n-1}$ deformation retracting onto $S^{n-1}$, computes $H_*(M\# N)$ from $H_*(M\sm D)$, $H_*(N\sm D')$, and $H_*(S^{n-1})$.

:::

[[PR-6PENU]]

## Further exact sequences

[[T-TZ3X7]]

[[T-2W5WN]]

## Relative homology

[[D-UEWPN]]

[[PR-P222G]]

A relative cycle is a chain in $X$ whose boundary lies in $A$, and a relative boundary is a chain that is a boundary modulo chains in $A$; the quotient that results is $H_n(X, A)$, and the good-pair theorem identifies it with the reduced homology of the quotient.

[[D-Y6LXB]]

[[D-2XKM5]]

For the cellular filtration of a CW complex, the [[D-CELLHM|cellular chain group]] $H_j(X^{(k)},X^{(k-1)})$ is free abelian on the $k$-cells for $j=k$ and $0$ otherwise, since $X^{(k)}/X^{(k-1)}$ is a wedge of $k$-spheres.

## Pairings

The Kronecker pairing evaluates a cohomology class on a homology class, and Poincaré duality and the universal coefficient theorem are stated through it.

[[D-VP4LC]]

[[D-EGHL6]]

## Duality

A fundamental class is the class in the top homology of a closed connected oriented $n$-manifold that restricts to the chosen generator of the local homology at every point; it exists and is unique.

[[D-TS7TZ]]

[[D-YD6DR]]

Capping with the fundamental class is then an isomorphism $H^k(M; R)\to H_{n-k}(M; R)$, and the hypotheses that a recalled statement drops are closedness and $R$-orientability. Closedness is not removable: the open $n$-ball has $H^0 = \ZZ$ and $H_n = 0$. The Möbius band does not witness the loss of orientability, since it fails closedness as well and satisfies the relative form $H^k(M;R)\cong H_{n-k}(M,\partial M;R)$; the closed witness is $\RP^2$, where $H^0 = \ZZ$ and $H_2 = 0$.

[[D-QP7WI]]

For a closed connected oriented $2k$-manifold the cup product composed with evaluation on the fundamental class is the intersection form on $H^k(M;\ZZ)$. Graded commutativity gives $I(\alpha,\beta) = (-1)^k I(\beta,\alpha)$, so the form is symmetric when $k$ is even, that is when $\dim M$ is divisible by $4$, and alternating when $k$ is odd: for $k = 1$ on $T^2$, $I(a,b) = 1$ and $I(b,a) = -1$ in the basis dual to the two circle factors.

[[D-6POU4]]

Alexander duality computes the homology of a complement from the cohomology of the set removed, with a degree shift of one, which is what makes the homology of such complements accessible at all. The hypotheses are that the removed set is nonempty, compact, locally contractible and proper; a finite CW subcomplex satisfies them, and an arbitrary compact subset need not be locally contractible.

[[D-5KDNB]]

## Exercises

[[P-S7WVQ]]

[[E-AUAOC]]
