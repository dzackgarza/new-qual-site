---
title: Homological algebra
order: 298
topics:
- Homological Algebra
- Exact Sequences
---

# Homological algebra

The exact sequences, resolutions and derived functors used in the homology chapter.

## Exact sequences

A sequence is exact at a term when the image of the incoming map equals the kernel of the outgoing one, and that single condition is what every diagram chase in the homology chapter unfolds into.

[[D-BJYH3]]

[[PR-QDIOC]]

A short exact sequence is the case of three terms, and it splits exactly when the middle term is the direct sum of the outer two.

[[D-SIUWU]]

[[D-3WX4Z]]

The five lemma is the diagram chase that reads an isomorphism of the middle off isomorphisms on the ends, and it is what turns a comparison of long exact sequences into a computation.

[[T-BRWA7]]

## Modules

The chain groups of a CW complex are free abelian, and a resolution is built from free modules, so bases, generating sets and linear independence are the data the constructions consume.

[[D-LIEMF]]

[[D-I7D56]]

[[D-DUCA5]]

[[D-5RWYR]]

A flat module is one for which tensoring preserves exactness, which is the property that makes a Tor group vanish.

[[D-FS52P]]

The group ring $R[G]$ is the ring over which the homology of a group is taken: its modules are the abelian groups carrying a $G$-action.

[[D-FHUV5]]

## Chain complexes

A chain complex is a graded module with $d^2 = 0$, and its homology is the quotient of the cycles by the boundaries. A quasi-isomorphism is a chain map inducing isomorphisms on homology, which is the sense in which two complexes present the same object.

[[D-36ONS]]

[[D-3VEC5]]

[[D-OH4ON]]

[[D-D2K6Z]]

[[D-EILQL]]

[[D-MQTEG]]

[[D-7UFN3]]

A chain homotopy is the algebraic analogue of a homotopy of maps, and homotopic chain maps induce the same map on homology.

[[D-5KMYI]]

[[D-HWN6T]]

## Resolutions and derived functors

A projective resolution replaces a module by a complex of projectives with the same homology in degree zero, and a left derived functor is computed by applying the functor to such a resolution and taking homology.

[[D-PKIY7]]

[[D-6B77N]]

[[D-S7L6M]]

## $\Tor$

$\Tor$ is the left derived functor of the tensor product, computed from a projective resolution in either variable.

[[D-4VGLT]]

[[FF-D2KJJ]]

## $\Ext$

$\Ext$ is the right derived functor of $\Hom$, computed from a projective resolution in the first variable or an injective resolution in the second.

[[D-BYIZA]]

[[FF-WZDSS]]

## $\Hom$

$\Hom_R(R, A)$ is $A$, the computation every resolution starts from.

[[FF-JXE7U]]

## Limits and colimits

A limit is a cone over a diagram through which every other cone factors, and a colimit is the dual. Products and inverse limits are limits; coproducts, pushouts and direct limits are colimits. The functors of this page commute with one of the two: tensor products preserve colimits, and $\Hom$ sends colimits in its first variable to limits.

[[D-QXER7]]

[[D-5MX7E]]

[[D-COC6C]]

[[D-OKSJJ]]

[[D-NODFN]]

::: {.example title="The $p$-localization and the $p$-adic integers"}
\envlist

- Coproducts, pushouts, and direct limits are colimits; for example, $\ZZ[1/p]$ is the direct limit of $\ZZ\xrightarrow{\times p}\ZZ\xrightarrow{\times p}\cdots$.

- Products, pullbacks, and inverse limits are limits; for example, the $p$-adic integers $\ZZ_{p}$ are the inverse limit of $\cdots\to\ZZ/p^2\to\ZZ/p$.
:::
