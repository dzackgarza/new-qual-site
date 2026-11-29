---
title: Classification of surfaces
order: 251
topics:
- Surfaces
- Classification of Surfaces
- Euler Characteristic
- Connected Sum
---

# Classification of surfaces

The classification of compact surfaces, the Euler characteristic, connected sums, and polygon models.

::: {.example title="Standard surfaces"}
\envlist

- the sphere $S^2$ [[D-SPHER|spheres and discs]];

- the torus $T^2$ [[D-TORUS|torus]];

- the real projective plane $\RP^2$ [[D-RPROJ|real projective space]];

- the Klein bottle $\KK$ [[D-KLEIN|Klein bottle]];

- the Möbius band $\mobiusband$ [[D-MOBIU|Möbius band]];

- the closed orientable surface of genus $g$, $\Sigma_g$, the [[D-CSUMM|connected sum]] of $g$ copies of $T^2$.

The Möbius band, the annulus $S^1\cross I$, $T^2$, $\KK$, and $\RP^2$ are quotients of a square by edge identifications:

![Pasting diagrams for the Möbius band, the annulus, $T^2$, $\KK$, and $\RP^2$](/assets/figures/PastingDiagrams.png)

:::

## The classification

### The classification theorem

[[T-NBARV]]

::: {.remark}
The edge word of a polygon with identifications determines the orientability, the number $b$ of boundary components and the Euler characteristic of the surface [[PR-JL5JP|polygon models for surfaces]].
For example, the torus and the annulus both have Euler characteristic $0$ and are not homeomorphic, since $b=0$ for the torus and $b=2$ for the annulus.

:::

[[FF-D5Q4S]] [[FF-WDTKX]]

[[PR-JL5JP]]

### Euler characteristic

The Euler characteristic is the alternating sum of the numbers of cells of a cell structure, so a polygon model gives it immediately as $V - E + F$, and it is additive over a decomposition into subcomplexes.

[[FF-W3AIU]]

[[D-SURFCH]]

[[PR-QV4U5]]

By the classification, the characteristic decides the surface within a family: $\chi=2$ gives the sphere alone, $\chi=-2$ gives $\Sigma_2$ or $N_4$, and $\chi=0$ gives the torus or the Klein bottle when the surface is closed and the annulus or the Möbius band when it has boundary.

[[FF-23V5J]]

[[FF-SM63J]]

[[FF-BOIT5]]

Connected sum obeys $\chi(M\# N) = \chi(M)+\chi(N)-2$, which is what lets the characteristic of a sum of copies be read off from the summands.

[[C-CT2NX]]

### Connected sums and polygon decompositions

The classification is proved by rewriting the polygon word of a given surface until it is in standard form. The rewrites start from the two decompositions below: cutting $\RP^2$ open identifies it as a Möbius band with a disc attached, and cutting a Klein bottle identifies it as two Möbius bands glued along their common boundary circle.

[[PR-GKRFP]]

[[PR-LIXWH]]

Passing a Klein-bottle summand through a projective-plane summand is the rewrite that leaves the two families of the theorem, and it is the step that makes the nonorientable case a connected sum of copies of $\RP^2$ rather than a list of two kinds of summand.

[[PR-BDH3V]]

