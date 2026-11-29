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

A covering map is a local homeomorphism that is evenly covered over every point of the base, and the evenly covered neighborhoods are what make a map into the base lift once a single point has been lifted.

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

A group acting on a space so that every point has a neighborhood disjoint from its translates has quotient the orbit space, and the quotient map is a covering with that group as deck group.

[[D-2PNEG]]

[[D-O5NN7]]

[[D-4VGAW]]

A Galois cover $\tilde X\to X$ with deck group $G=\Deck(\tilde X)$ is a principal $G$-bundle for discrete $G$: the group acts freely on $\tilde X$ with quotient $X$, and the covering trivializes over an evenly covered neighborhood [@Hat02, §1.3].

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

[[T-F4PQY]]

[[PR-BHJGY]]

A cover is normal exactly when the corresponding subgroup is normal, and in that case the deck group is the quotient of the fundamental group by that subgroup.

[[T-F4PQY]]

## Coverings of manifolds

A covering of a manifold is a manifold of the same dimension, orientability lifts to the total space, and the Euler characteristic multiplies by the number of sheets for a covering of closed orientable surfaces.

[[D-COVORI]]

[[D-COVBND]]

[[D-COVCHI]]
