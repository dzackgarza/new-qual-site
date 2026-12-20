---
schema: qual/card@1
id: P-PBVSZ
kind: problem
title: The element $\sum x_i y_i$ of an algebra with invariant form is well-defined
  and central
classification:
  areas:
  - algebra
  topics:
  - Bilinear Forms
  - Algebras
  - Centralizers and Normalizers
relations: []
review: draft
---

::: {.problem}
Let $A$ be a finite-dimensional algebra over a field $F$ equipped with a non-degenerate symmetric bilinear form $\qty{\cdot,\cdot}: A \times A \to F$.
Let $x_1,\ldots,x_n$ be a basis for $A$ and $y_1,\ldots,y_n$ be the dual basis with respect to the given form, i.e., $\qty{x_i,y_j} = \delta_{i,j}$ for all $i,j = 1,\ldots,n$.

(a) Show that the element $$z \coloneqq \sum_{i=1}^n x_i y_i$$ is well defined independent of the initial choice of the basis $x_1,\ldots,x_n$.

(b) Assume for the remainder of the question that the form $\qty{\cdot,\cdot}$ is *invariant*, which means that $\qty{ab,c} = \qty{a,bc}$ for all $a,b,c \in A$.
Show that $\qty{[a,b],c} = \qty{a,[b,c]}$ where $[\cdot,\cdot]$ is the commutator.

(c) Let $a \in A$ be any element and suppose that $[a,x_i] = \sum_{j=1}^n \lambda_{ij} x_j$ and $[a,y_i] = \sum_{j=1}^n \mu_{ij} y_j$ for scalars $\lambda_{ij}, \mu_{ij} \in F$.
Show that $\lambda_{ij} + \mu_{ji} = 0$.
Deduce that $z$ lies in the *center* of the algebra $A$.
(You may find the identity $[a,xy] = [a,x]y + x[a,y]$ helpful here.)
:::

::: {.solution}

::: pf

::: {.pf-step}
(a) The element $z$ does not depend on the basis.

::: pf-proof
Let $x_1',\ldots,x_n'$ be another basis with dual basis $y_1',\ldots,y_n'$. Write $x_j' = \sum_i a_{ij}x_i$ and $y_i = \sum_j b_{ij}y_j'$. Then
$$
\qty{x_j',y_i} = \sum_k a_{kj}\qty{x_k,y_i} = a_{ij},
\qquad
\qty{x_j',y_i} = \sum_k b_{ik}\qty{x_j',y_k'} = b_{ij},
$$
so $a_{ij}=b_{ij}$. Hence
$$
z = \sum_i x_i y_i = \sum_{i,j} b_{ij} x_i y_j'
= \sum_{i,j} a_{ij} x_i y_j' = \sum_j x_j' y_j' = z'.
$$
:::

:::

::: {.pf-step #s2}
(b) $\qty{[a,b],c} = \qty{a,[b,c]}$.

::: pf-proof
By symmetry and invariance,
$$
\qty{[a,b],c} = \qty{ab,c}-\qty{c,ba} = \qty{a,bc}-\qty{cb,a} = \qty{a,bc-cb} = \qty{a,[b,c]}.
$$
:::

:::

::: {.pf-step #s3}
(c) $\lambda_{ij}+\mu_{ji}=0$.

::: pf-proof
Pairing the expansions with the dual bases, and using step [](#s2){.pf-ref},
$$
\lambda_{ij} = \qty{[a,x_i],y_j} = -\qty{[x_i,a],y_j} = -\qty{x_i,[a,y_j]} = -\mu_{ji}.
$$
:::

:::

::: {.pf-step}
(c) $z$ lies in the center of $A$.

::: pf-proof
For every $a\in A$, the identity $[a,xy]=[a,x]y+x[a,y]$ gives
$$
[a,z] = \sum_i \qty{[a,x_i]y_i + x_i[a,y_i]} = \sum_{i,j}\lambda_{ij}x_jy_i + \sum_{i,j}\mu_{ji}x_jy_i = \sum_{i,j}\qty{\lambda_{ij}+\mu_{ji}}x_jy_i,
$$
which is $0$ by step [](#s3){.pf-ref}.
:::

:::

:::

:::
