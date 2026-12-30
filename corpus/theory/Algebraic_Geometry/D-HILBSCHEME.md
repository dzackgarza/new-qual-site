---
schema: qual/card@1
id: D-HILBSCHEME
kind: definition
title: The Hilbert functor and the Hilbert scheme
classification:
  areas:
  - algebraic-geometry
  topics:
  - Hilbert Schemes
  - Moduli
  - Flat Families
relations:
- kind: uses
  target: D-L6ERW
- kind: related-to
  target: T-COHFLATCHI
- kind: related-to
  target: D-CRVMOD
review: draft
prompts:
- What is the Hilbert scheme?
---

::: {.definition title="Hilbert functor"}
Let $S$ be a Noetherian scheme, $X \to S$ a projective morphism with a relatively very ample invertible sheaf $\OO_X(1)$, and $P \in \QQ[m]$. For a locally Noetherian $S$-scheme $T$, write $X_T=X\times_ST$.
The \dfn{Hilbert functor} $\operatorname{Hilb}^P_{X/S}$ sends a locally Noetherian $S$-scheme $T$ to the set of closed subschemes $Z \subseteq X \times_S T$ that are flat over $T$ and whose fibres $Z_t \subseteq X_t$, for $t \in T$, have Hilbert polynomial $m \mapsto \chi(Z_t, \OO_{Z_t}(m)) = P(m)$; it acts on morphisms $T' \to T$ by pullback of subschemes.
The total Hilbert functor $\operatorname{Hilb}_{X/S}$ sends $T$ to all closed subschemes of $X\times_ST$ flat over $T$, with no fixed Hilbert polynomial condition; pullback again defines its action on morphisms.
:::

::: {.theorem title="Grothendieck: representability in the projective case"}
Let $S$ be a Noetherian scheme, $\pi\colon X\to S$ a projective morphism, $L$ a relatively very ample invertible sheaf on $X$, $E$ a coherent $\OO_X$-module, and $\Phi\in\QQ[\lambda]$.
Then the functor $\operatorname{Quot}^{\Phi,L}_{E/X/S}$ is represented by a projective $S$-scheme $\operatorname{Quot}^{\Phi,L}_{E/X/S}$ [@Nit05, Theorem 5.1].
Setting $E=\OO_X$ identifies $\operatorname{Hilb}_{X/S}$ with $\operatorname{Quot}_{\OO_X/X/S}$: a closed subscheme $Z\subseteq X_T$ that is flat and proper over $T$ corresponds to the surjection $\OO_{X_T}\to\OO_Z$ of coherent sheaves on $X_T$, whose kernel is the ideal sheaf of $Z$ in $X_T$ and so recovers $Z$ [@Nit05, §1, The Functors Hilb and Quot].
So for $L=\OO_X(1)$ and $\Phi=P$ the functor $\operatorname{Hilb}^P_{X/S}$ of the definition is represented by a projective $S$-scheme, the \dfn{Hilbert scheme} $\operatorname{Hilb}^P(X/S)$; the universal family is a closed subscheme $\mathcal{Z}\subseteq X\times_S\operatorname{Hilb}^P(X/S)$, flat over $\operatorname{Hilb}^P(X/S)$, pulling back to $Z$ along the unique morphism $T\to\operatorname{Hilb}^P(X/S)$ classifying $Z$.
For a flat family $Z\subseteq X_T$, its fibre Hilbert polynomial is locally constant on $T$ [@Nit05, §1, Stratification by Hilbert Polynomials].
For each polynomial $P$, let $T_P\subseteq T$ be the open-and-closed subscheme on which the fibre polynomial is $P$.
The restrictions $Z\times_TT_P$ are classified by unique maps $T_P\to\operatorname{Hilb}^P(X/S)$; since $T=\coprod_PT_P$, these maps combine into a unique morphism $T\to\coprod_P\operatorname{Hilb}^P(X/S)$.
Conversely, pullback of the universal families along the restrictions of such a morphism recovers $Z$.
Thus the total functor is the coproduct of the fixed-polynomial functors as Zariski sheaves, not their pointwise coproduct as presheaves.
:::

::: {.theorem title="Quasi-projective representability"}
Let $S$ be Noetherian, $X\to S$ quasi-projective, and $L$ a relatively very ample line bundle. For a coherent $\OO_X$-module $E$ and $P\in\QQ[m]$, the Quot functor of coherent quotients of $E_T$ that are flat over $T$, have support proper over $T$, and have fibre Hilbert polynomial $P$ with respect to $L$ is represented by a quasi-projective $S$-scheme [@Nit05, Theorem 6.3 and §1]. In particular, taking $E=\OO_X$ represents the fixed-polynomial Hilbert functor of flat closed subschemes $Z\subseteq X_T$ that are proper over $T$. By local constancy of the fibre polynomial, the disjoint union of these schemes represents the total Hilbert functor with that properness condition. Unlike in the projective case, properness of the family cannot be omitted.
:::

::: {.theorem title="The Stacks Project's Hilbert functor"}
Let $S$ be a scheme and $f\colon X\to B$ a morphism of algebraic spaces over $S$ of finite presentation.
The functor $\operatorname{Hilb}_{X/B}$ of Stacks Project Situation 99.9.1 (tag 0CZY) sends $T$ to the closed subspaces $Z\subseteq X\times_BT$ such that $Z\to T$ is flat, proper and of finite presentation; its data contain no Hilbert polynomial and no relatively ample sheaf.
If $f$ is separated as well as of finite presentation, then this functor is an algebraic space locally of finite presentation over $B$ (Stacks Project, Proposition 99.9.4, tag 0D01).
A representing object carries a universal family: the identity morphism corresponds under Yoneda to a closed subspace $\mathcal{Z}\subseteq X\times_B\operatorname{Hilb}_{X/B}$, flat over the base, whose pullback along $T\to\operatorname{Hilb}_{X/B}$ is the family classified by that morphism.
For $X\to S$ projective with $\OO_X(1)$ fixed and $P\in\QQ[m]$, $\operatorname{Hilb}^P_{X/S}$ is the subfunctor of this one on which the fibres have polynomial $P$, and Grothendieck's theorem represents that subfunctor by a projective scheme; Proposition 99.9.4 does not supply projectivity and is not a substitute for it.
:::

::: {.example title="Different Hilbert polynomials on different components"}
Let $k$ be a field, $S=\Spec k$, $X=\PP^1_k$, and $T=\Spec k\sqcup\Spec k$. Take a $k$-rational point of $X$ over the first component and the whole $\PP^1_k$ over the second.
Their disjoint union in $X_T$ is a flat closed family with fibre polynomials $1$ and $m+1$.
It belongs to $\operatorname{Hilb}_{X/S}(T)$, but not to $\operatorname{Hilb}^P_{X/S}(T)$ for any single $P$.
Its classifying map sends the two components of $T$ to the respective fixed-polynomial schemes.
:::

::: {.example}
Let $k$ be a field and $X = \PP^n_k$.

- For $P = 1$, a closed subscheme of $\PP^n_k$ with Hilbert polynomial $1$ is a $k$-point, and $\operatorname{Hilb}^1(\PP^n_k) \cong \PP^n_k$ with $\mathcal{Z}$ the diagonal.

- For $d \geq 1$ and $P(m) = \binom{m+n}{n} - \binom{m-d+n}{n}$, the Hilbert polynomial of a degree-$d$ hypersurface, from the sequence $0 \to \OO(m-d) \to \OO(m) \to \OO_H(m) \to 0$, every closed subscheme with Hilbert polynomial $P$ is a hypersurface $V(F)$ of degree $d$, and $\operatorname{Hilb}^P(\PP^n_k) \cong \PP(H^0(\PP^n_k, \OO(d))) \cong \PP^{N}_k$ with $N = \binom{n+d}{d} - 1$.
:::
