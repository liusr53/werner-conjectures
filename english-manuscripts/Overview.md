# Overview of the research collection on the Werner endpoint

Author placeholder. Prepared 27 November 2026.

Status: unreviewed overview of an unreviewed research collection. Priority is not claimed. The general finite-copy Werner conjecture is open and no physical counterexample has been constructed.

## Abstract

This collection studies the endpoint $\alpha=-1/2$ of the three-level Werner family. After partial transposition and removal of the positive normalisation, the question is whether $Q_n(C)=\langle \operatorname{vec}C,W^{\otimes n}\operatorname{vec}C\rangle$ is nonnegative for every $n$ and every matrix $C$ of rank at most two, with $W=I-|\Omega\rangle\langle\Omega|/2$. The collection contains theorems for infinite families with restricted support, exact finite certificates, equivalent reformulations of the full problem, necessary conditions for seven-qutrit codes, and explicitly defined formal points that are not physical states. We organise these results by the strength of their hypotheses and by the level at which each computation was checked. No manuscript in the collection proves the general conjecture, and a formal probability vector satisfying necessary conditions is never identified with a realisable code. The reading order, shared notation, trust levels, and remaining gaps are stated below.

## 1. The question and the normalisation

Let $F|a,b\rangle=|b,a\rangle$ and $\Omega=\sum_{a=0}^{2}|aa\rangle$. The Werner state at $\alpha=-1/2$ is proportional to $I-F/2$. Partial transposition on the second subsystem gives $W=I-|\Omega\rangle\langle\Omega|/2$ after dropping a positive scalar. The Schmidt number of a pure input equals the rank of its coefficient matrix. Thus the endpoint conjecture is

$$
Q_n(C)\ge 0\qquad(n\ge 1,\ \operatorname{rank}C\le 2).
$$

We write $n$ or $N$ for the number of physical Werner copies. A seven-qutrit code corresponds to $n=7$. For a code projector $P$ we set $\rho=P/2$ and $E_n(\rho)=2^nQ_n(\rho)$; the vectorisation of $\rho$ has squared norm $1/2$. Consequently the four-copy unit-vector bound and the seven-site code bound are not directly comparable by numerical size.

## 2. Map of the manuscripts

| File | Result | Hypothesis strength | Status |
|---|---|---|---|
| `FiveWordTheorem.md` | One-sided five-word theorem for all $n$; 108 residual classes; 225,616 coefficients in the last four classes | Restricted one-sided support | Theorem, finite certificates |
| `FourWordBound.md` | Sharp four-word bound $Q_4\ge 3O/8$; rank-three example with $-1/16$ | Both sides restricted to a four-word support | Theorem and explicit example |
| `GeneralCase.md` | Four-copy interval $-209/49790<m_4\le 0$; solvable families; stabiliser and postselection cases | General input for the interval, restricted for the families | Interval uses an external certificate |
| `TwoSetReduction.md` | Two-set equivalence and supermultiplicative ratio $\Theta_N$ | General input | Equivalent reformulation |
| `PurityAndMoments.md` | Purity amplification and Haar-moment reformulation | General input | Equivalent reformulation; first three moments checked |
| `CodeDistance.md` | Negative witness implies a same-code family of linear distance; concatenation; local maximally mixed reduction | Conditional on a counterexample | Reduction, not a theorem about actual codes |
| `SevenSiteConditionalEncoding.md` | $105p_7\le 3p_1+9p_3+5p_5$; Schmidt number at least three for an associated state | Two-erasure seven-qutrit codes | Necessary condition |
| `ThreeCopies.md` | Short discriminant $\Delta(p)\ge 0$; code-class bound $E_7\ge-0.643304244$; spectral reduction | Three-copy moment model and real-code subclass | Necessary conditions and bounds |
| `CSSBound.md` | $E_7\ge 13$ for seven-qutrit CSS codes of distance at least three, with equality | CSS subclass | Theorem in a restricted code class |

The common notation and bibliography are `REPRODUCE.md` and `REFERENCES.bib`. Script names alone are not treated as proofs; each manuscript states what its computations check.

## 3. Results that hold for infinitely many lengths

The one-sided five-word theorem says that if Alice's support lies in the span of at most five basis strings of a sitewise product basis, then $Q_n\ge 0$ for every complex rank-two input and every Bob-side support. The reduction to finite length gives $n\le\binom{k-1}{2}$ for a minimal counterexample supported on $k$ words. For $k=5$, the remaining representatives occur at four, five, and six copies. The 108 residual classes were resolved by 326 short certificates except for four cases numbered 17, 21, 42 and 53; these were settled by two independent integer expansions of 225,616 coefficients, and each has a rank-two zero vector, so the minimum is exactly zero. See `FiveWordTheorem.md`.

Other solvable families include one-sided supports inside a ternary classical code of minimum distance $\delta>n/2$, certain tensor products of internally entangled pairs, stabiliser trees with bounded input degree, and at most three unconstrained sites. The four-word bound and the rank-three example show that the rank-two restriction is essential at fixed support. See `FourWordBound.md` and `GeneralCase.md`.

For completely general four-copy inputs the interval is $-209/49790<m_4\le0$. The lower bound uses Tomar's published interior certificate at $t=4979/10000$; its 4,893 blocks were not recomputed locally. This is an external dependency and is labelled as such in `GeneralCase.md`.

## 4. Equivalent formulations of the full problem

Three reformulations replace the original positivity statement by finite algebraic targets. The two-set formulation uses disjoint equal-size ternary word sets $S,T$ and the matrix $D_S=\mathbf1_S\mathbf1_S^{\mathsf T}$. The relevant ratio $\Theta_N$ is supermultiplicative, so a uniform bound $\Theta_N\le\exp(o(N))$ would imply the exact constant one for all lengths. The purity formulation asks whether every normalised two-dimensional compression satisfies $2\operatorname{Tr}\sigma^2\le\operatorname{Tr}\sigma_A^2+\operatorname{Tr}\sigma_B^2$. The moment formulation asks for nonnegativity of a rational sequence $g_k=\mathbb E[q(1-q)^k]$; the first three values have been checked exactly. See `TwoSetReduction.md` and `PurityAndMoments.md`.

The same-code reduction shows that a counterexample at any length yields a counterexample supported on a rank-two projective code, with equal Schmidt weights and with Alice and Bob using the same encoding after orthogonal marking. This is the bridge from the Werner problem to quantum codes; see `CodeDistance.md`.

## 5. Quantum-code results and their limits

If a negative code projector exists, concatenation with the five-qubit perfect code produces negative witnesses of length $n_0 5^r$ and distance at least $3^r$. A longer outer-code construction gives distance at least $cN$ with $c>0$ depending on the initial witness. Conversely, it suffices to prove nonnegativity for all sufficiently long codes that are locally maximally mixed up to order $t=\lfloor N/30\rfloor$. This is a structural reduction, not evidence that such a negative code exists.

At seven sites, measuring local swaps on two copies of $\rho=P/2$ gives $E_7=\sum_j(-3)^jp_j$. For codes correcting two known erasures,

$$
105p_7\le 3p_1+9p_3+5p_5,
\qquad
3p_2+2p_4+6p_5\ge 2p_0+3p_1+8p_3+4p_6+5p_7.
$$

The first is derived from a conditional-encoding lemma and the second from three-copy permutation moments together with partial-transpose positivity. They exclude four published-looking exchange profiles as realisable two-erasure code statistics, and the associated two-copy states have Schmidt number at least three. For the same real-code class the best lower bound obtained here is

$$
E_7\ge -\frac{5533445778299495981526801628852883}
{8601600000000000000000000000000000}>-0.644,
$$

with zero attained by a stabiliser construction. A stronger three-copy model still admits an exact $E_7=-1/4$ rational point, but it has not been decomposed into a convex mixture of real Choi vectors. See `SevenSiteConditionalEncoding.md` and `ThreeCopies.md`.

For the CSS subclass of distance at least three, the lower bound $E_7\ge 13$ is attained. Its proof uses Weyl expansion, normaliser cosets, and Parseval identities; it does not rely on the external three-copy endpoint certificate. See `CSSBound.md`.

## 6. From seven sites back to arbitrary length

Let $s=2\cdot3^n$ and $h_n=\bigotimes_i(2F_i-I)$. On the Bose-symmetric subspace of $m$ systems of dimension $s$, let $\lambda_{n,m}$ be the least eigenvalue of the averaged swap operator. Then the minimum $e_n$ over rank-at-most-two physical states obeys

$$
\lambda_{n,m}\le e_n\le
\frac{m(m-1)\lambda_{n,m}+(2m+s)(5^n+2(-1)^n)}
{(m+s)(m+s+1)}.
$$

At $n=7$, a symmetric extension with energy at most $-1/2$ at any $m\ge314665$ would force a genuine negative witness. The full conjecture is equivalent to a spectral inequality for $m_n=n5^n$ along infinitely many $n$; the allowed error tends to zero, whereas any true finite witness keeps a fixed negative value when prolonged by pure states. No such unbounded spectral estimate is available. See `ThreeCopies.md`.

## 7. Evidence layers and trust levels

We distinguish four layers. First, analytic derivations such as the conditional-encoding lemma and the Haar averaging formula are proofs in the usual sense and require human review. Second, exact integer or rational eliminations verify finite certificates such as the 108-class residuals, the 225,616 coefficients, the 69 equalities and 949 inequalities, and the seven-site discriminant. Third, external certificates such as Tomar's four-copy interior data and published endpoint results are cited, not recomputed. Fourth, formal probability or moment points are feasibility data for finite linear or semidefinite systems; they are not quantum states and do not establish existence of a real code.

A partial Lean kernel check covers the core definitions, the 108-class residuals, the Choi equalities and inequalities, and the final-four coefficient certificates. It does not cover every manuscript in this collection. Statements about formalisation must therefore remain scoped to the files and theorems actually checked.

## 8. Scope and open problems

The general conjecture is not proved. No physical counterexample is known. The $E_7=-1/4$ moment point has not been lifted to a real code mixture. The uniform two-set estimate and all higher Haar moments remain open. The 4,893-block external certificate has not been independently recomputed. Priority and novelty have not been confirmed for the specific statements here. Scripts check finite algebra; they do not replace analytic review, independent implementation, or peer review. See `REPRODUCE.md` for commands, data and hashes, and `REFERENCES.bib` for the shared bibliography.

## References

See `REFERENCES.bib` for the shared bibliography. Individual manuscripts list the entries they use.
