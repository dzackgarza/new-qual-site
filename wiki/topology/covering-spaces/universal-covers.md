---
title: Universal covers and the classification of covers
order: 221
topics:
- Covering Spaces
- Covering Transformations
- Universal Cover
- Group Actions
---

# Universal covers and the classification of covers

The basic properties of a covering map, the lifting criteria, deck transformations, and the classification of connected covering spaces by subgroups of the fundamental group.

## The lifting properties

A covering map is a local homeomorphism that is evenly covered over every point of the base, and the evenly covered neighborhoods are what make a path into the base lift once its starting point has been lifted. They do not lift an arbitrary map: a point of $S^1$ lifts to the universal cover $\RR$, but the identity map $S^1\to S^1$ has no lift $S^1\to\RR$ at all, since $\RR$ is contractible and the identity is not null-homotopic.

[[D-ANO2D]]

[[D-OISBB]]

[[D-HOCNK]]

Paths lift uniquely from a chosen starting point, and homotopies lift uniquely from a chosen lift of one end. Both are uniqueness statements as much as existence statements, which is what makes them produce well-defined maps rather than choices.

[[T-SKJB2]]

The lifting criterion decides whether a map into the base lifts at all, and it requires the source to be path-connected and locally path-connected; without local path-connectedness the subgroup condition does not suffice.

[[T-EF5IX]]

A covering induces an injection on fundamental groups, and the image is the subgroup of classes whose lifts are loops. This is the map the classification is stated in terms of.

[[PR-R5EN3]]

## Universal covers

A universal cover is a covering whose total space is simply connected, so it covers every other connected cover of the base.

[[D-BX3WD]]

Existence needs all three of path-connectedness, local path-connectedness and semilocal simple connectivity of the base, and the third is the one that is usually omitted: the Hawaiian earring is path-connected and locally path-connected and has no universal cover.

[[D-EPQ54]]

[[PR-UBJ6P]]

A group acting on a space so that every point has a neighborhood disjoint from all its translates has the orbit space as quotient, and the quotient map is a normal covering. The group is the deck group of that covering when the space is path-connected, and not otherwise: the hypothesis is part of the statement, and it is what separates a deck group from the group that happens to act.

[[T-O44GI]]

[[D-2PNEG]]

[[D-O5NN7]]

[[D-4VGAW]]

Let $\tilde X\to X$ be a Galois cover with $\tilde X$ and $X$ path-connected and deck group $G=\Deck(\tilde X)$. Then $G$ acts freely on $\tilde X$ with quotient $X$, and the covering trivializes over an evenly covered neighborhood, so $p$ is a principal $G$-bundle for discrete $G$ [@Hat02, §1.3]. Without connectedness the deck group of a normal cover need not act freely: for $\RR\sqcup\RR\sqcup\RR\to S^1$ given by $t\mapsto e^{it}$ on each copy, the deck group contains an independent translation of each copy and every permutation of the three, so it is far larger than the $\ZZ/3$ that acts.

\begin{tikzcd}
G 
  \ar[r] 
& 
\tilde X
  \ar[d] 
\\
& 
X 
\end{tikzcd}

[[D-MWD2L]]

The fundamental group of the base acts on each fiber by lifting loops, and this action is what identifies the fiber with the cosets of the subgroup that fixes a point.

[[D-6BK54]]

## The classification of covers

The connected covering spaces of a base correspond to the subgroups of its fundamental group, and the correspondence needs the base path-connected, locally path-connected and semilocally simply connected.

[[T-1C38C]]

The number of sheets of a connected cover is the index of its subgroup, which is what makes the correspondence compute a cover rather than only classify one.

[[PR-BHJGY]]

A cover is normal exactly when the corresponding subgroup is normal, and in that case the deck group is the quotient of the fundamental group by that subgroup.

[[T-F4PQY]]

## Coverings of manifolds

A covering of a manifold is a manifold of the same dimension, orientability lifts to the total space, and the Euler characteristic multiplies by the number of sheets for a covering of closed orientable surfaces.

[[D-COVORI]]

[[D-COVBND]]

[[D-COVCHI]]
