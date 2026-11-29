---
title: Point-set definitions
order: 1
topics:
- Point-Set Topology
- Topological Spaces
- Bases
- Closure
- Closed Sets
- Subspace Topology
- Product Topology
- Quotient Spaces
- Quotient Topology
- Countability
---

# Point-set definitions

The definitions the point-set chapter is built from, grouped by the construction they introduce. The definitions used by the later chapters are on those chapters' pages.

::: {.remark title="The prefix \"locally\""}
For a property $P$ of spaces, "$X$ is locally $P$" has two definitions in use: every $x\in X$ has some neighborhood with property $P$, or every $x\in X$ has a neighborhood basis of sets with property $P$.
Local connectedness and local path connectedness use the second.
:::

## Topologies, bases, subspaces, and products

A topology on a set is a family of subsets closed under arbitrary unions and finite intersections, and every other construction here is a way of producing one: by a basis, by restriction to a subset, by a product, or by a quotient.

[[D-2TZAI]]

[[FD-AHIOS]]

[[FD-EQPN4]]

[[D-MVBYO]]

[[D-WKURJ]]

The product topology is the coarsest topology making every projection continuous, and it is not the box topology when the index set is infinite. The distinction is the one that decides which theorems about products of compact spaces hold.

[[D-JKH35]]

[[D-C5THN]]

[[D-LB2LS]]

[[D-JMRPA]]

[[D-EMJTU]]

A cover and its refinement are the data of every compactness and paracompactness statement, and local finiteness is what paracompactness asks of a refinement.

[[D-AOJG3]]

[[D-P6XCN]]

[[D-6JJJU]]

## Closed sets, closure, and limit points

The closed sets determine the topology as well as the open ones do, and closure, interior, and boundary are the three derived operations the separation and compactness arguments are written in.

[[D-UI7ZL]]

[[D-ASXW6]]

[[D-5VCMJ]]

[[D-3KS2F]]

[[D-Y6JAS]]

[[D-D7AFV]]

[[D-KJBAK]]

An infinite intersection of open sets need not be open, which is why the definition of a topology asks for finite intersections only.

::: {.example}
An infinite intersection of open sets need not be open: in $\RR$, $\bigcap_{n\geq 1} (-1/n, 1/n) = \theset{0}$, which is closed and not open.
:::

## Maps and subspaces

Continuity is the condition that preimages of open sets are open, and the variants recorded here are the conditions that turn a continuous bijection into a homeomorphism, embed a space in another, or retract one onto a subspace.

[[D-AEAAD]]

[[D-Q5272]]

[[D-BCNUH]]

[[D-NCLVD]]

[[D-KWWVL]]

[[D-3ZBXG]]

[[D-RT2FT]]

[[D-VZS33]]

[[D-GDXFZ]]

A local homeomorphism is the point-set hypothesis a covering map satisfies, and it is weaker than being a covering: it says every point has a neighborhood carried homeomorphically onto an open set, not that the base is evenly covered.

[[FD-ONITX]]

[[FD-2XUJ5]]

## Connectedness

Connectedness is the refusal to split into two disjoint nonempty open pieces, and path connectedness is the same refusal for maps out of the interval. The two differ, and the standard witness is the topologist's sine curve.

[[D-YO6NZ]]

[[D-FAEYE]]

[[D-X73EB]]

[[D-VZFJQ]]

The local forms are the hypotheses of the lifting criteria of the covering-space chapter, which need local path connectedness rather than path connectedness.

[[D-GYBZ2]]

[[D-7JSLO]]

## Compactness

Compactness is the finite-subcover property, and the card that defines it opens the section. Two forms sit beside it: limit point compactness, which compactness implies in every space, and sequential compactness, which compactness implies in a metric space and neither implies nor is implied by it in general. The section also records conditions that are not variants of finite-subcover compactness.

[[D-EILKJ]]

[[FD-PMA24]]

[[FD-DXTBN]]

[[D-7ALR2]]

[[D-5EOQZ]]

[[D-MQSFD]]

[[D-HQSEQ]]

## Countability and separation

The countability axioms bound the size of a base at a point or of the whole topology; the separation axioms separate points from points, points from closed sets, and closed sets from closed sets. The metrization theorems are the statements that a separation axiom plus a countability axiom gives a metric.

[[D-E2NWN]]

[[D-23NTI]]

[[D-3O6QH]]

[[D-ZFRV4]]

[[D-EPTMG]]

[[D-YEQC3]]

[[D-4DXA7]]

::: {.example title="Counterexamples for separation axioms"}
\envlist

- Not $T_0$: the space $\theset{ f\colon\RR\to \CC\st \int_\RR \abs{f}^2 < \infty }$ with the topology of the seminorm $\norm{f}_2$, since two functions that agree almost everywhere have the same neighborhoods.

- $T_0$ but not $T_1$: $\Spec R$ with the Zariski topology, for a commutative ring $R$ with a prime ideal that is not maximal.
  The closure of a point $\mathfrak p$ is $V(\mathfrak p)$, so the points of $\Spec R \sm \mspec R$ are not closed.
:::

## Constructions on spaces

The pullback is the subspace of the product on which two maps agree, and the pushout is the quotient that glues two spaces along a common subspace. Attaching a cell is the case of the pushout in which one of the two spaces is a disc.

[[D-ITBUT]]

[[D-VWYRN]]

[[D-5S7PK]]

## Analysis and metric spaces

The metric-space definitions are the ones the compactness and completeness arguments of the real-analysis chapters use, recorded here because the point-set chapter states its theorems in metric form first.

[[D-B7CYY]]

[[D-D5G27]]

[[D-2GCTV]]

[[D-SDMMS]]

[[FF-VWKGM]]

[[D-WGYSB]]
