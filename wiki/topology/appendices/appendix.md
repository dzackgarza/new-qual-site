---
order: 299
title: Cohomology products, homotopy groups, and periodicity
---

# Cohomology products, homotopy groups, and periodicity

## Cup and cap products

The cup product makes the cohomology of a space a graded ring, and the cap product $\frown\colon H_p(X;R)\cross H^q(X;R)\to H_{p-q}(X;R)$ makes the homology $H_*(X;R)$ a graded module over that ring [@Hat02, §3.3]. Both are needed before any statement can be made about a space's cohomology ring rather than its cohomology groups, and two spaces with the same cohomology groups can be separated by the ring.

[[D-B2JER]]

[[D-RQS4J]]

[[D-TK4QD]]

## The long exact sequence of a pair

A pair of spaces produces a long exact sequence
$$
\cdots\to H_n(A)\to H_n(X)\to H_n(X,A)\to H_{n-1}(A)\to\cdots
$$
relating the homology of the subspace, of the space, and of the pair. The third term is the relative group, not the homology of the quotient: the identification $H_n(X,A)\cong \tilde H_n(X/A)$ holds for good pairs [@Hat02, Proposition 2.22], and it is that identification which turns a computation of the quotient into a computation of the pair and back.

[[D-UEWPN]]

## Higher homotopy groups

The higher homotopy groups are the homotopy classes of maps of cubes into the space, and unlike homology they are not computable from a cell structure. The two theorems that give access to them are Hurewicz, which compares the first nontrivial one with homology, and Freudenthal, which says the suspension map is an isomorphism in a range.

[[D-EUX36]]

[[T-GL7E6]]

[[T-HZUM7]]

## Constructions on spaces

The three constructions below are the ones every statement about homotopy types is phrased in: the mapping cylinder replaces a map by an inclusion up to homotopy, the mapping cone replaces it by a cofibration, and the mapping path space replaces it by a fibration.

[[D-RMQ7W]]

[[D-TFVPD]]

[[D-TPTOG]]

## Moore and Eilenberg--MacLane spaces

A Moore space $M(G,n)$ is a CW complex whose only nonzero reduced homology group is $\tilde H_n(M(G,n);\ZZ)\cong G$, for an arbitrary abelian group $G$: take a wedge of $n$-spheres, one for each generator of a presentation of $G$, and attach one $(n+1)$-cell for each relation [@Hat02, Example 2.40]. The cyclic case $M(\ZZ/m, n) = S^n\cup_m e^{n+1}$ is the one-cell example, and the attaching map's degree is the relation it imposes.

[[D-KC4BS]]

The homotopy analogue replaces homology by homotopy: the Eilenberg--MacLane space $K(G,n)$ has $G$ as its only nonzero homotopy group. The two are different objects, and $\RP^2$ separates them: it is a Moore space $M(\ZZ/2, 1)$, while $\pi_2(\RP^2)\cong\ZZ$ keeps it from being a $K(\ZZ/2, 1)$.

[[D-MENR4]]

## Homotopy groups of spheres

The table of homotopy groups of spheres is Hatcher's [@Hat02, §4.1], extracted there from Toda's *Composition methods in homotopy groups of spheres* (1962). In that table $\ZZ/n$ is written $n$ and $0$ is the trivial group.

|       | $\pi_1$ | $\pi_2$ | $\pi_3$ | $\pi_4$ | $\pi_5$ | $\pi_6$ | $\pi_7$ | $\pi_8$ | $\pi_9$ | $\pi_{10}$ | $\pi_{11}$ | $\pi_{12}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $S^1$ | $\ZZ$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $S^2$ | 0 | $\ZZ$ | $\ZZ$ | 2 | 2 | 12 | 2 | 2 | 3 | 15 | 2 | $2\oplus 2$ |
| $S^3$ | 0 | 0 | $\ZZ$ | 2 | 2 | 12 | 2 | 2 | 3 | 15 | 2 | $2\oplus 2$ |
| $S^4$ | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | $\ZZ\oplus 12$ | $2\oplus 2$ | $2\oplus 2$ | $24\oplus 3$ | 15 | 2 |
| $S^5$ | 0 | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | 24 | 2 | 2 | 2 | 30 |
| $S^6$ | 0 | 0 | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | 24 | 0 | $\ZZ$ | 2 |
| $S^7$ | 0 | 0 | 0 | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | 24 | 0 | 0 |
| $S^8$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | 24 | 0 |

For $n\geq2$ the covering $S^n\to\RP^n$ of [[D-RPROJ|real projective space]] gives $\pi_k(\RP^n)\cong\pi_k(S^n)$ for $k\geq2$ and $\pi_1(\RP^n)\cong\ZZ/2$ [@Hat02, Example 1.43]:

|       | $\pi_1$ | $\pi_2$ | $\pi_3$ | $\pi_4$ | $\pi_5$ | $\pi_6$ | $\pi_7$ | $\pi_8$ | $\pi_9$ | $\pi_{10}$ | $\pi_{11}$ | $\pi_{12}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\RP^1$ | $\ZZ$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $\RP^2$ | 2 | $\ZZ$ | $\ZZ$ | 2 | 2 | 12 | 2 | 2 | 3 | 15 | 2 | $2\oplus 2$ |
| $\RP^3$ | 2 | 0 | $\ZZ$ | 2 | 2 | 12 | 2 | 2 | 3 | 15 | 2 | $2\oplus 2$ |
| $\RP^4$ | 2 | 0 | 0 | $\ZZ$ | 2 | 2 | $\ZZ\oplus 12$ | $2\oplus 2$ | $2\oplus 2$ | $24\oplus 3$ | 15 | 2 |

For [[D-CPROJ|complex projective space]] the fibration $S^1\to S^{2n+1}\to\CP^n$ of [@Hat02, Example 4.44] gives $\pi_2(\CP^n)\cong\ZZ$ and $\pi_k(\CP^n)\cong\pi_k(S^{2n+1})$ for $k\geq3$ by the long exact sequence of homotopy groups of a fibration [@Hat02, Theorem 4.41]:

|       | $\pi_1$ | $\pi_2$ | $\pi_3$ | $\pi_4$ | $\pi_5$ | $\pi_6$ | $\pi_7$ | $\pi_8$ | $\pi_9$ | $\pi_{10}$ | $\pi_{11}$ | $\pi_{12}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\CP^1$ | 0 | $\ZZ$ | $\ZZ$ | 2 | 2 | 12 | 2 | 2 | 3 | 15 | 2 | $2\oplus 2$ |
| $\CP^2$ | 0 | $\ZZ$ | 0 | 0 | $\ZZ$ | 2 | 2 | 24 | 2 | 2 | 2 | 30 |
| $\CP^3$ | 0 | $\ZZ$ | 0 | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | 24 | 0 | 0 |
| $\CP^4$ | 0 | $\ZZ$ | 0 | 0 | 0 | 0 | 0 | 0 | $\ZZ$ | 2 | 2 | 24 |

## Bott periodicity

Bott periodicity is the statement that the homotopy groups of the stable orthogonal, unitary and symplectic groups are periodic, with period $8$ for $O$ and $Sp$ and period $2$ for $U$: the two sequences repeat rather than changing with the degree.

[[PR-B0TT5]]
