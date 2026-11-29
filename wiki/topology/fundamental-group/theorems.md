---
title: Homotopy and homotopy groups
order: 202
topics:
- Homotopy Equivalence
- Homotopy
- Homotopy Type
- Higher Homotopy Groups
- Homotopy Groups
- Hurewicz Theorem
---

# Homotopy and homotopy groups

Homotopies and homotopy equivalence, the fundamental group and van Kampen's theorem, and the higher homotopy groups.

## Homotopies and homotopy equivalence

A homotopy is a map $h\colon X\cross I\to Y$, written $h_t(x)\coloneqq h(x,t)$; two maps related by one are homotopic, and the homotopy class of a map is its class under the equivalence relation this generates.

[[D-Z7I7F]]

[[D-IZI3T]]

[[D-HFR32]]

[[D-MGRZP]]

[[D-K43GA]]

A space is contractible exactly when its identity map is nullhomotopic.

[[D-QMJHY]]

The hypothesis that source and target are CW complexes is what the next theorem needs: a weak homotopy equivalence of arbitrary spaces need not have a homotopy inverse.

[[T-SDEOY]]

The homotopy extension property is a property of the pair $(X, A)$ rather than of $A$ alone, and every CW pair has it.

[[D-KVAI3]]

Deformation retraction is transitive: if two spaces each deformation retract onto a common subspace, they are homotopy equivalent to each other.

::: {.remark}
If spaces $X$ and $Y$ both deformation retract onto a common subspace $A$, then $X \homotopic A \homotopic Y$.
:::

[[D-6UHU7]]

[[D-J6XOC]]

## The fundamental group

A path is a map out of $I$, and the fundamental group at $x_0$ is the set of homotopy classes of paths from $x_0$ to $x_0$, under concatenation.

[[D-EBNUE]]

[[D-GFM35]]

Van Kampen's theorem requires $U_1$, $U_2$ and their intersection to be open, path-connected and nonempty, and the basepoint to lie in the intersection.

[[T-BTPU4]]

[[D-WSFYS]]

[[D-JDDCP]]

For a group acting on a space such that every point has a neighborhood moved off its translates, the quotient map is a covering and the group is the deck group of that covering.

[[T-O44GI]]

[[PR-3APOT]]

[[PR-OO3DH]]

The fundamental group of a CW complex depends only on its $2$-skeleton, so attaching cells of dimension $3$ and higher changes no $\pi_1$.

[[PR-FG4DK]]

## Higher homotopy groups

For $n\geq 1$, the $n$th homotopy group is the set of homotopy classes of maps $(I^n, \del I^n)\to (X, x_0)$ sending $\del I^n$ to $x_0$. For $n\geq 2$ it is abelian, and for $n = 1$ it is the fundamental group.

[[D-EUX36]]

[[D-4QNEW]]

The relative homotopy groups of a pair are defined by maps of the triple $(D^n, S^{n-1}, s_0)$, with homotopies through maps of triples.

[[D-VUDRJ]]

The Hurewicz theorem requires $n\geq 2$ and $X$ $(n-1)$-connected. Its $n=1$ case is a statement about the abelianization of $\pi_1$, not the statement that $\pi_1$ and $H_1$ agree.

[[T-GL7E6]]

[[T-HZUM7]]

[[T-I2X3M]]
