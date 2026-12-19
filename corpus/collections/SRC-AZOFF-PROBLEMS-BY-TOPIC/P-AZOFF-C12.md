---
schema: qual/card@1
id: P-AZOFF-C12
kind: problem
title: Möbius transformations preserving the extended real line
classification:
  areas: [complex-analysis]
  topics:
  - Fractional Linear Transformations
relations: []
review: draft
audit:
- event: source-checked
  by: gpt-5.6-sol
  date: 2026-09-14
  note: Checked against Conformal mapping, Problem 12, in the deterministic MinerU Flash extraction assets/attachments/Azoff Problems by Topic_extracted.md.
- event: source-corrected
  by: chatgpt
  date: 2026-09-21
  note: >-
    Page 3 of the retained PDF really prints T(alpha)=alpha in condition (d);
    vector inspection confirms that the overbars occur only in the beta
    equality. The printed claim that (a)--(d) are all equivalent is false:
    T(z)=-1/z satisfies (a)--(c) but has only the fixed points +/-i. The card
    retains the four printed conditions and corrects only the requested
    implication pattern.
- event: solution-written
  by: chatgpt
  date: 2026-09-21
- event: solution-reviewed
  by: chatgpt
  date: 2026-09-21
  note: >-
    Proved (a)--(c) equivalent, proved (d) implies them by comparing T with
    conjugation composed with T composed with conjugation at the three
    distinct points alpha, beta, and conjugate beta, and verified the
    counterexample T(z)=-1/z. The source error is recorded in COMPLAINTS.md.
- event: source-checked
  by: claude-opus-5-5
  date: 2026-10-29
  note: 'Source asked to prove (a)-(d) equivalent, false for T(z) = -1/z; the statement asks for (a)-(c) equivalent and (d) sufficient. The rendered erratum remark is removed.'
---

::: {.problem}
(Can omit; related to the discussion of symmetry) Let $T$ be the Möbius transformation
$$
T(z)=\frac{az+b}{cz+d}.
$$
Consider the following conditions.

(a) $T$ maps $\RR \cup \{\infty\}$ onto itself.

(b) It is possible to choose $a, b, c, d \in \RR$.

(c) $\overline{Tz} = T(\overline{z})$ for every $z \in \CC \cup \{\infty\}$.

(d) There exist $\alpha \in \RR$ and $\beta \in \CC \setminus \RR$ satisfying $T(\alpha) = \alpha$ and $T(\overline{\beta}) = \overline{T\beta}$.

Prove that (a), (b), and (c) are equivalent. Prove that (d) implies these
conditions, and show that the converse need not hold.
:::

::: {.solution}
Let $\widehat{\RR}=\RR\cup\theset{\infty}$ and let
$$
\begin{aligned}
J:\widehat{\CC}&\longrightarrow\widehat{\CC},\\
J\qty{z}&=\bar z,\qquad J\qty{\infty}=\infty.
\end{aligned}
$$
The fixed-point set of $J$ is exactly $\widehat{\RR}$.

::: pf

::: {.pf-step #s1}

Condition (b) implies condition (c).

::: pf-proof

Choose a representative $T\qty{z}=\frac{az+b}{cz+d}$ with
$a,b,c,d\in\RR$ and $ad-bc\neq0$.
For every finite $z$ at which the stated fractions are finite,
$$
\overline{T\qty{z}}
=
\frac{a\bar z+b}{c\bar z+d}
=
T\qty{\bar z}.
$$
The same identity holds at the pole and at $\infty$ in the Riemann sphere,
because real coefficients make the pole and the corresponding extended
values conjugation-invariant. Hence $J\circ T=T\circ J$
on all of $\widehat{\CC}$, which is condition (c).

:::

:::

::: {.pf-step #s2}

Condition (c) implies condition (a).

::: pf-proof

Assume $J\circ T=T\circ J$. If $x\in\widehat{\RR}$, then $J\qty{x}=x$, so
$\qty{J\circ T}\qty{x}=\qty{T\circ J}\qty{x}=T\qty{x}$.
Thus $T\qty{x}$ is fixed by $J$, and therefore
$T\qty{\widehat{\RR}}\subseteq\widehat{\RR}$.

Taking inverses in $J\circ T=T\circ J$ gives $T^{-1}\circ J=J\circ T^{-1}$.
The same argument applied to $T^{-1}$ gives
$T^{-1}\qty{\widehat{\RR}}\subseteq\widehat{\RR}$. Equivalently,
$\widehat{\RR}\subseteq T\qty{\widehat{\RR}}$. Hence
$T\qty{\widehat{\RR}}=\widehat{\RR}$, which is condition (a).

:::

:::

::: {.pf-step #s3}

Condition (a) implies condition (b).

::: pf-proof

Assume $T\qty{\widehat{\RR}}=\widehat{\RR}$.
Choose three distinct finite points $x_1,x_2,x_3\in\RR$
none of which is the pole of $T$. Then $y_j=T\qty{x_j}\in\RR$
for $j=1,2,3$, and the $y_j$ are distinct because $T$ is injective.

Define
$$
\begin{aligned}
A\qty{z}&=\frac{\qty{z-x_2}\qty{x_3-x_1}}{\qty{z-x_1}\qty{x_3-x_2}},\\
B\qty{z}&=\frac{\qty{z-y_2}\qty{y_3-y_1}}{\qty{z-y_1}\qty{y_3-y_2}}.
\end{aligned}
$$
Both are Möbius transformations with real coefficients, and
$$
\begin{aligned}
A\qty{x_1}&=\infty,&A\qty{x_2}&=0,&A\qty{x_3}&=1,\\
B\qty{y_1}&=\infty,&B\qty{y_2}&=0,&B\qty{y_3}&=1.
\end{aligned}
$$
Therefore $S=B\circ T\circ A^{-1}$ fixes the three points $\infty,0,1$.
A Möbius transformation fixing $\infty$ has zero lower-left coefficient;
fixing $0$ then forces its upper-right coefficient to vanish; fixing $1$
forces the two remaining diagonal coefficients to agree up to the common
projective scalar. Hence $S$ is the identity.

Thus $T=B^{-1}\circ A$.
Both $A$ and $B^{-1}$ have real coefficients, so their composition admits
real coefficients. This is condition (b).

:::

:::

::: {.pf-step #s4}

Conditions (a), (b), and (c) are equivalent.

::: pf-proof

Steps [](#s1){.pf-ref}, [](#s2){.pf-ref} and [](#s3){.pf-ref} give the cycle
$\text{(b)}\Longrightarrow\text{(c)}\Longrightarrow\text{(a)}\Longrightarrow\text{(b)}$.

:::

:::

::: {.pf-step #s5}

Condition (d) implies condition (c).

::: pf-proof

Assume condition (d). Thus there are $\alpha\in\RR$ and $\beta\in\CC\sm\RR$
such that $T\qty{\alpha}=\alpha$ and
$T\qty{\bar\beta}=\overline{T\qty{\beta}}$.
Define the Möbius transformation $S=J\circ T\circ J$.

Since $\alpha$ is real,
$S\qty{\alpha}=\qty{J\circ T}\qty{\alpha}=\alpha=T\qty{\alpha}$.
Using the second hypothesis in (d),
$$
\begin{aligned}
S\qty{\beta}&=\qty{J\circ T}\qty{\bar\beta}=\overline{T\qty{\bar\beta}}=\overline{\overline{T\qty{\beta}}}=T\qty{\beta},\\
S\qty{\bar\beta}&=\qty{J\circ T}\qty{\beta}=\overline{T\qty{\beta}}=T\qty{\bar\beta}.
\end{aligned}
$$
The three points $\alpha,\beta,\bar\beta$ are distinct. Two Möbius
transformations agreeing at three distinct points are equal, so $S=T$.
Thus $J\circ T\circ J=T$, and composing on the right with $J$ gives
$J\circ T=T\circ J$.
This is condition (c).

:::

:::

::: {.pf-step #s6}

Condition (d) therefore implies each of (a), (b), and (c).

::: pf-proof

Step [](#s5){.pf-ref} gives (c), and step [](#s4){.pf-ref} gives the equivalence of (a)--(c).

:::

:::

::: {.pf-step #s7}

The converse implication from (a)--(c) to (d) is false.

::: pf-proof

Consider $T\qty{z}=-\frac1z$.
It is represented by the real matrix
$$
\begin{pmatrix}
0&-1\\
1&0
\end{pmatrix},
$$
so it satisfies condition (b), and hence conditions (a) and (c) by step
[](#s4){.pf-ref}.

Its fixed points satisfy $z=-\frac1z$, equivalently $z^2=-1$.
Thus its only fixed points are $z=\pm i$.
Neither is real, and $\infty$ is not fixed because $T\qty{\infty}=0$.
Consequently there is no $\alpha\in\RR$
with $T\qty{\alpha}=\alpha$, so condition (d) fails.

:::

:::

::: {.pf-step}

The implication pattern for the four conditions is
$\boxed{\text{(d)}\Longrightarrow\text{(a)}\Longleftrightarrow\text{(b)}\Longleftrightarrow\text{(c)}}$,
and the implication from (a)--(c) back to (d) need not hold.

::: pf-proof

Step [](#s4){.pf-ref} proves the three-way equivalence, step [](#s6){.pf-ref} proves the implication
from (d), and step [](#s7){.pf-ref} disproves the converse.

:::

:::

:::

:::
