---
schema: qual/card@1
id: E-HAT-4.G-4
kind: problem
title: Nerve lemma for subcomplex covers of CW complexes
classification:
  areas:
  - topology
  topics:
  - CW Complexes
  - Homotopy Equivalence
relations: []
review: draft
audit:
- event: solution-written
  by: gemini-3.7-flash
  date: 2026-08-29
- event: source-corrected
  by: claude
  date: 2026-11-01
  note: >-
    Statement repaired against Hatcher's printed text: the card had dropped printed matter
    (a bracketed hint or pointer, or a printed sentence) that an audit located by word-by-word
    comparison with tmp/hat/AT.txt, and that this session re-verified at the cited lines before
    applying the repair. The restored text is the printed wording and the mathematics of the
    statement is otherwise unchanged.
- event: source-checked
  by: claude
  date: 2026-11-08
  note: >-
    Read Hatcher pp.458-460: Proposition 4G.1 (homotopy equivalences on vertex spaces give h.e. of realizations), Proposition 4G.2 for open covers via partition of unity, Corollary 4G.3 (nerve), and the definition of ΔX_U as in the proof. The subcomplex cover's diagram has X_σ=∩_{i∈σ}X_i again a subcomplex, and CW complexes are paracompact [VBKT] as in the printed hint.
- event: solution-reviewed
  by: claude
  date: 2026-11-08
  note: >-
    The previous 'homotopy gluing lemma therefore proves by cellular induction' asserted without carrying out induction or stating the lemma. Replaced by explicit skeleta induction: over int e, p^{-1}(int e)=int e×Δ^{\cardinality{J(e)}-1} with J(e)={i|e⊂X_i}, contractible fiber; (X^n,X^{n-1}) and (Y^n,Y^{n-1}) are CW pairs with HEP, and p is a homotopy equivalence on Y^{n-1} by induction and on the attached n-cells by the product structure, so the gluing lemma (Prop. 0.6.2) gives p:Y^n→X^n a homotopy equivalence, hence p:ΔX_U→X. The nerve corollary then follows from Proposition 4G.1 applied to X_σ→*.
- event: source-checked
  by: claude
  date: 2026-11-19
  note: >-
    Read against Hatcher, Exercise 4 of §4.G, printed p. 460, with Proposition 4G.1 (p. 458),
    Proposition 4G.2 (p. 459) and Corollary 4G.3. The skeleton induction is right: over an open
    cell $e$ the preimage is $\operatorname{int}e\times\Delta^{\cardinality{J(e)}-1}$ with the
    projection as bundle map, the attaching data give CW pairs on both sides, the map is a homotopy
    equivalence on the subspace and on the attached cells, and the gluing lemma plus the colimit
    over skeleta finishes; the nerve corollary from Proposition 4G.1 applied to the constant diagram
    is right too. One gap found and left open, recorded here rather than repaired this session: the
    step asserts that $J(e)=\{i:e\subset X_i\}$ is finite 'since $e$ is compact', and compactness of
    $e$ does not bound the number of subcomplexes containing it — an index family with infinitely
    many copies of one subcomplex is a counterexample to that sentence. What makes the step work is
    local finiteness of the cover, under which each cell lies in finitely many $X_i$; the printed
    exercise does not state that hypothesis, so the card should either assume it or treat infinite
    $J(e)$ as a colimit of finite-dimensional simplices. Everything downstream of that sentence
    presupposes it. Not claimed: a published solution, and no certificate.
- event: solution-reviewed
  by: claude
  date: 2026-11-20
  note: >-
    The open gap recorded on this card is not closed but is now stated where it belongs, and the
    step that carried a false citation is replaced. (1) The claim that $J(e)$ is finite "since $e$
    is compact" is removed: finiteness is now a hypothesis on the cover, stated in the first step
    and in the audit, with the infinite case named as not proved here rather than asserted. (2) The
    skeleton step cited "the homotopy gluing lemma (or Proposition 0.6.2)", which is not a statement
    of Hatcher's; no such proposition exists, and the lemma it names is false in the form used,
    because the map on the attached pieces is not a homotopy equivalence on the quotients: over a
    cell the piece is $K_e\times D^n$ with $K_e$ contractible, so $Y^n/Y^{n-1}$ is a wedge of
    suspensions of contractible spaces while $X^n/X^{n-1}$ is a wedge of spheres. The skeleton step
    now factors $Y^n\to X^n$ through the pushout $Y^{n-1}\cup_{X^{n-1}}X^n$: Proposition 0.18
    replaces the attaching data by maps that ignore $K_e$, and the pushout lemma, stated and proved
    in its own step, does the rest. (3) The steps are given labels and the page locators are
    removed. Not checked: no certificate; the infinite-$J(e)$ case, and the comparison between the
    realization of the subcomplex diagram and that of any open thickening of the cover, are not
    written out.
- event: solution-written
  by: chatgpt
  date: 2026-12-04
  note: >-
    Replaced the invalid skeletal pushout proof and its finiteness restriction for
    issue #202. Verified Exercise 4 and Propositions 4G.1–4G.2 and Corollary 4G.3 in
    Hatcher, and the common neighborhood construction and intersection identity in
    his Appendix, Proposition A.5 and the following paragraph. The proof now
    compares the canonical projections for the subcomplex cover and its open
    thickening over the same nerve. Ramras, Variations on the Nerve Theorem,
    Definition 5.1 and Proposition 5.4, independently confirms the neighborhood
    properties (DOI 10.1007/s00454-025-00809-3). The exercise statement is unchanged.
---

::: {.problem}
Show that Proposition 4G.2 and its corollary hold also for CW complexes and covers by families of subcomplexes.
[CW complexes are paracompact; see [VBKT].]
:::

::: {.solution}

Let $\mathcal K=(K_i)_{i\in I}$ be any indexed cover of the CW complex $X$ by subcomplexes. For each nonempty finite $\sigma\subseteq I$, put $K_\sigma=\bigcap_{i\in\sigma}K_i$. The nerve $N(\mathcal K)$ has simplices precisely those $\sigma$ with $K_\sigma\ne\varnothing$. Its barycentric subdivision is the base of the complex of spaces $X_{\mathcal K}$, with vertex spaces $K_\sigma$ and maps $K_\sigma\hookrightarrow K_\tau$ for nonempty $\tau\subseteq\sigma$. The realization $\Delta X_{\mathcal K}$ can be described as the quotient of the disjoint union of the products $K_\sigma\times\Delta^\sigma$, where $\Delta^\sigma$ is the simplex on $\sigma$, glued along the faces by the inclusions of intersections [@Hat02, Proposition 4G.2]. Write $p_{\mathcal K}:\Delta X_{\mathcal K}\to X$ for the map induced by the first-coordinate projections followed by inclusion into $X$. Use the same notation for an open cover.

::: pf

::: {.pf-step #neighborhoods}

There is an assignment $A\mapsto U(A)$ on subcomplexes of $X$ such that $U(A)$ is open, $A\hookrightarrow U(A)$ is a homotopy equivalence, $U(\varnothing)=\varnothing$, and
$$
U\left(\bigcap_{j=1}^m A_j\right)=\bigcap_{j=1}^m U(A_j)
\qquad(m\geq 1)
$$
for all finite families of subcomplexes.

::: pf-proof

Fix characteristic maps for every cell of $X$ and use the neighborhoods $U(A)=N_\varepsilon(A)$ from [@Hat02, Proposition A.5], with $\varepsilon_\alpha=1/2$ for every cell and every $A$. These are open neighborhoods that deformation retract onto $A$. In dimension zero the construction starts with $A\cap X^0$; at each positive-dimensional cell not belonging to $A$, it adds only the outer radial collar lying over points of the previously constructed neighborhood in the boundary's image. Consequently the construction adds nothing for $A=\varnothing$.

For the same choices of characteristic maps and radii, the intersection identity $N_\varepsilon(A)\cap N_\varepsilon(B)=N_\varepsilon(A\cap B)$ for subcomplexes $A,B$ is stated immediately after [@Hat02, Proposition A.5]. Induction on $m$ gives the displayed identity, since finite intersections of subcomplexes are again subcomplexes. In particular the assignment is order-preserving: if $A\subseteq B$, then $U(A)=U(A)\cap U(B)$.

:::

:::

::: {.pf-step #comparison}

The cover $\mathcal U=(U(K_i))_{i\in I}$ is open, has the same nerve as $\mathcal K$, and the inclusions of intersections induce a homotopy equivalence $f:\Delta X_{\mathcal K}\to\Delta X_{\mathcal U}$.

::: pf-proof

Every $K_i$ is contained in $U(K_i)$, so these open sets cover $X$. For each nonempty finite $\sigma\subseteq I$, step [](#neighborhoods){.pf-ref} gives
$$
U_\sigma=\bigcap_{i\in\sigma}U(K_i)=U(K_\sigma).
$$
Hence $U_\sigma$ is empty if and only if $K_\sigma$ is empty. The nerves agree as simplicial complexes on the same index set. For every simplex $\sigma$ of this nerve, the inclusion $j_\sigma:K_\sigma\hookrightarrow U_\sigma$ is a homotopy equivalence by step [](#neighborhoods){.pf-ref}. For each face $\tau\subseteq\sigma$, the square formed by $j_\sigma,j_\tau$ and the two face inclusions commutes, since all four maps are inclusions into subspaces of $X$. These inclusions therefore give a map of complexes of spaces over the common barycentric subdivision. By [@Hat02, Proposition 4G.1], the induced map $f$ is a homotopy equivalence.

:::

:::

::: {.pf-step #projection}

The canonical map $p_{\mathcal K}:\Delta X_{\mathcal K}\to X$ is a homotopy equivalence.

::: pf-proof

The map $f$ of step [](#comparison){.pf-ref} sends a point represented by $(x,t)\in K_\sigma\times\Delta^\sigma$ to the point represented by $(j_\sigma(x),t)\in U_\sigma\times\Delta^\sigma$. Both projections send these representatives to $x\in X$; thus
$$
p_{\mathcal K}=p_{\mathcal U}\circ f.
$$
Every CW complex is paracompact, and $\mathcal U$ is an open cover, so $p_{\mathcal U}$ is a homotopy equivalence by [@Hat02, Proposition 4G.2]. The composite of this map and $f$ is a homotopy equivalence. Only finite intersections were used, so this argument applies to arbitrary indexed covers, including covers with infinitely many members containing a given cell.

:::

:::

::: pf-step

If every nonempty finite intersection $K_\sigma$ is contractible, then $X$ is homotopy equivalent to the geometric realization of $N(\mathcal K)$.

::: pf-proof

Over the same barycentric subdivision, form the constant complex of spaces with one-point vertex spaces and identity edge maps. The unique maps $K_\sigma\to *$ commute with every face inclusion and are homotopy equivalences by the contractibility hypothesis. Applying [@Hat02, Proposition 4G.1] gives a homotopy equivalence from $\Delta X_{\mathcal K}$ to the realization of the constant complex of spaces. The latter realization is the geometric realization of the barycentric subdivision of $N(\mathcal K)$, homeomorphic to the geometric realization of the nerve itself. Combining this equivalence with step [](#projection){.pf-ref} proves the corollary [@Hat02, Corollary 4G.3].

:::

:::

:::

:::
