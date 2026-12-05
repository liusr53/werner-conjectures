# Three-copy joint criteria for seven-qutrit codes and spectral bounds at arbitrary copy number

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. This manuscript reports necessary conditions and finite-length bounds, and does not resolve the Werner distillability conjecture.

## Abstract

Let $U$ be an isometric encoding of one logical qubit into seven qutrits correcting any two known erasures, let $P=UU^\dagger$ and $\rho=P/2$, and let $p_j$ be the probability of exactly $j$ antisymmetric outcomes among the seven local swaps measured on two copies of $\rho$. We prove the necessary inequality $3p_2+2p_4+6p_5\ge 2p_0+3p_1+8p_3+4p_6+5p_7$, which also holds for non-stabiliser and degenerate codes and for unequal one-site reductions. The proof preserves off-diagonal matrix elements between branches of the same code, passes to a separable three-copy moment model that stays positive after transposition of the third copy, and combines permutation-moment identities with an exact rational certificate. The inequality excludes the distributions $(26,21,51,9,18,1,1,1)/128$ and $(37,28,48,1,9,2,2,1)/128$ together with their convex mixtures. We further prove that a bipartite state built from the first distribution has Schmidt number at least three, record exact lower bounds for real codes, and derive a spectral reduction with explicit error at arbitrary copy number. The general conjecture remains open, no physical counterexample is constructed, and formal moment points are not physical states.

## 1. Introduction

At the endpoint $\alpha=-1/2$ of the three-level Werner family, the distillability question asks whether a matrix $C$ of Schmidt rank at most two can satisfy
$$
Q_n(C)=\langle \operatorname{vec}C, W^{\otimes n}\operatorname{vec}C\rangle<0,
\qquad W=I-\frac{1}{2}|\Omega\rangle\langle\Omega|,\quad |\Omega\rangle=\sum_{a=0}^{2}|aa\rangle.
$$
A quantum error-correcting code produces a structured family of rank-two projectors, and a negative local-swap energy for such a projector yields a negative witness by concatenation. The finite-length case of seven qutrits is therefore a natural test bed; see `CodeDistance.md` for the concatenation step.

The starting point of this manuscript is the conditional-encoding inequality of `SevenSiteConditionalEncoding.md`, which states $105p_7\le 3p_1+9p_3+5p_5$ for every seven-qutrit two-erasure code and excludes the distribution $(37,28,48,1,9,2,2,1)/128$. That argument tests projections one at a time. It does not constrain the joint matrix elements between different projected branches. The present manuscript keeps those off-diagonal elements by passing to three copies of the same code. This yields a stronger necessary inequality,
$$
3p_2+2p_4+6p_5\ \ge\ 2p_0+3p_1+8p_3+4p_6+5p_7. \tag{1}
$$
Inequality (1) is proved under the same system hypothesis as the earlier lemma, and it excludes both distributions just mentioned.

What is proved here is a linear necessary condition on the swap distribution, a Schmidt-number lower bound for an explicitly constructed bipartite state, several rational lower bounds on the energy of real codes, and a spectral reduction relating finite symmetric extensions to the rank-two optimisation at arbitrary length. What is not proved is the nonnegativity of the local-swap energy for the whole class of seven-position two-erasure codes, the vanishing of the error term in the spectral reduction, or the physical realisability of any negative formal point. Formal moment models are positive matrices satisfying a finite list of linear constraints; they are not asserted to be moment vectors of physical encodings. The general Werner conjecture is open and priority for the specific statements below is unconfirmed.

The result sits between two companion manuscripts. `SevenSiteConditionalEncoding.md` supplies the one-site conditioning lemma and the first candidate exclusion. `CSSBound.md` supplies a sharp lower bound for a different, structural subclass, namely ternary CSS codes, together with diagnostics of a formal energy-minus-one-quarter point. The present manuscript supplies the common three-copy machinery and the copy-number reduction used to interpret those diagnostics. Each manuscript is self-contained.

The remainder is organised as follows. Section 2 fixes conventions. Section 3 states and proves (1). Section 4 works out the two candidate exclusions. Section 5 establishes the Schmidt-number certificate. Section 6 reports the free-variation bounds. Section 7 derives the spectral reduction. Section 8 collects exactly solvable cases and obstructions. Sections 9 and 10 state the scope and the reproduction data.

## 2. Setup and normalisation

Let $\mathcal H=(\mathbb C^3)^{\otimes7}$ and let $U:\mathbb C^2\to\mathcal H$ be an isometry. Write $P=UU^\dagger$ and $\rho=P/2$, so that $\operatorname{Tr}\rho=1$, $\rho^2=\rho/2$, and $\operatorname{Tr}\rho^3=1/4$. The Knill-Laflamme condition for correction of any two known erasures is
$$
U^\dagger O_S U=c(O_S)\,I_2 \qquad\text{for every }O_S\text{ supported on }S\subseteq\{1,\dots,7\},\ |S|\le 2. \tag{KL}
$$
No stabiliser, permutation symmetry, or equality of the one-site reductions is assumed. In particular non-stabiliser and degenerate codes are admitted.

For two copies, let $F_i$ swap the $i$-th factors and set $F_{\rm all}=\bigotimes_{i=1}^{7}F_i$. The operator $2F_i-I$ has eigenvalue $1$ on the symmetric and $-3$ on the antisymmetric subspace. Let $\Pi_S$ project onto exact antisymmetry on $S$ and symmetry on its complement, and let $p_j$ be the probability of the event that exactly $j$ positions are antisymmetric. Then
$$
E_7=\sum_{j=0}^{7}(-3)^j p_j
=\operatorname{Tr}\!\left[\rho^{\otimes2}\bigotimes_{i=1}^{7}(2F_i-I)\right].
$$
This is the sign convention used throughout: a negative energy means a negative expectation of the Werner operator at the endpoint.

For three copies, the symmetric group $S_3$ permutes the three systems at a single physical site. A three-copy moment model is a collection of numbers
$$
m_g=\operatorname{Tr}\!\left[\omega\prod_{i=1}^{7}U_{g_i}\right],\qquad g=(g_1,\dots,g_7)\in S_3^7,
$$
where $U_g$ denotes the unitary permutation representation at one site and $\omega$ is a state on the triple of copies. After merging permutations related by the relevant symmetries, the independent real moments number $153$, and every one of them satisfies $|m_g|\le1$. Any equality between moments, any positivity condition, and any constraint on the $p_j$ must be read with this normalisation.

Finally, for a ternary operator $D$ acting on a physical register, $\operatorname{Tr}(\rho D)$ denotes its code expectation, and the Weyl expansion $3F=\sum_D D\otimes D^\dagger$ is used only to convert error enumeration quantities into squared Frobenius norms; see `CSSBound.md` for the same identity in a stabiliser setting.

## 3. The main inequality

**Theorem 1.** Let $U:\mathbb C^2\to(\mathbb C^3)^{\otimes7}$ satisfy (KL) and set $\rho=UU^\dagger/2$, with $p_j$ defined as in Section 2. Then
$$
3p_2+2p_4+6p_5\ \ge\ 2p_0+3p_1+8p_3+4p_6+5p_7 .
$$
The hypothesis permits non-stabiliser and degenerate codes and arbitrary one-site reductions.

The proof is spread over the next four subsections. It is a derivation of a necessary condition, not an extremal characterisation of the attainable $p_j$.

### 3.1 A separable three-copy state with a positive partial transpose

Begin with $\rho^{\otimes3}$, the three copies of the real encoded state. At each physical site apply the same unitary to all three copies and average over the local unitary group; then average over permutations of the seven physical positions and over complex conjugation. Call the resulting state $\omega$. Each averaging step is a convex mixture, so $\omega\succeq0$; the conjugation step gives $\omega^{T_3}\succeq0$, where $T_3$ transposes the entire third encoded copy. Because the averages act identically on the three copies, $\omega$ is separable between the copies, and because the observable $\bigotimes_i(2F_i-I)$ is invariant under them, the single-site swap statistics $p_j$ are unchanged. Hence the real code need not possess any of the averaged symmetries.

Earlier tests applied separate projections to pairs of copies. Projecting discards the matrix elements between different projected subspaces. The three-copy model retains them: those off-diagonal elements are exactly the moments $m_g$ with $g_i$ a nontrivial permutation at some site, and they are constrained by positivity of both $\omega$ and $\omega^{T_3}$ together with the erasure equalities below.

### 3.2 Permutation moments, the $v_j$ identity, and cycle reductions

Fix a transposition $s\in S_3$ and let $v_j$ denote the expectation of applying $s$ simultaneously at a set of $j$ positions. Grouping the seven-site exchange outcomes by the number $i$ of antisymmetric results gives
$$
v_j=\sum_{i=0}^{7}\frac{p_i}{\binom7j}
\sum_b(-1)^b\binom ib\binom{7-i}{j-b}. \tag{4}
$$
Here the inner sum is the Krawtchouk coefficient counting choices of $b$ antisymmetric sites inside a set of size $j$.

Two further identities come from partial traces of a rank-two state. Left-multiplying the permutation at all seven positions by a transposition different from $s$ replaces $v_j$ by $v_j/2$; this is the partial-trace identity $\rho^2=\rho/2$. Applying a three-cycle simultaneously at all seven positions gives $\operatorname{Tr}\rho^3=1/4$. These relations are linear in the moments and are included among the seventeen additional moment identities used in Section 3.4.

### 3.3 Cross-copy erasure identities

Write the normalised Choi vector of $U$ as
$$
|J\rangle=\frac{|0\rangle U|0\rangle+|1\rangle U|1\rangle}{\sqrt2},
$$
with the leading qubit denoted $R$. The two-position part of (KL) gives $\rho_{Rij}=I_R/2\otimes\rho_{ij}$, so the reference decouples from every pair of physical sites. Applying this to three copies yields, for all $t,a,b\in S_3$,
$$
m_{t,t,t,t,t,ta,tb}=h_t\,m_{e,e,e,e,e,a,b},
\qquad h_e=1,\quad h_{\rm transposition}=\frac12,\quad h_{\rm 3-cycle}=\frac14 . \tag{5}
$$
The seven positions enter (5) through five slots carrying $t$ and two carrying $ta$ and $tb$. There are $216$ independent equalities of this form. They are the algebraic expression of the fact that, once the reference permutation moves the third copy, the remaining reference factor contributes a trace of a two-dimensional permutation operator, namely $1$, $1/2$, or $1/4$ according to the cycle type.

The $153$ moments must therefore satisfy simultaneously the $216$ equalities (5), the seventeen identities of Section 3.2, and the positivity of $\omega$ and $\omega^{T_3}$. This joint system is the source of the extra strength over one-branch-at-a-time arguments; see `SevenSiteConditionalEncoding.md` for the argument that uses only a subset of these constraints.

### 3.4 The short certificate and the coefficient inequalities

Write the complete system of linear moment equalities in the form $Am=b(p)$. The certificate exhibits a collection of compressed vectors for the original and the transposed state. Adding their nonnegative quadratic forms produces a linear functional $L=c^\mathsf{T}m$ with $L\ge0$, and a rational vector $y$. Since $|m_g|\le1$,
$$
0\le L\le y^\mathsf{T}b(p)+\|c-A^\mathsf{T}y\|_1=\sum_{i=0}^{7}B_i p_i . \tag{6}
$$
The final equality uses $\sum_i p_i=1$, and the rounding residual in the dual certificate is included in the right-hand side. For the new candidate of Section 4 the right-hand side of (6) has the exact value
$$
-\frac{6373201549526578303304854873}{1228800000000000000000000000000000}.
$$
The verifier builds, in the $27$-dimensional single-site space, six permutations, their dual basis, and the corresponding partial transposes, and then constructs the seven-site compression using integer polynomials. The certificate was found with semidefinite programming; checking it requires only integer and rational arithmetic. The local bases, normalisations, and compression formulas are listed in the proof-details note of the accompanying package.

To convert (6) into (1), introduce the error-enumeration coefficients
$$
d_{ti}=(2(-1)^i-1)\,[z^t](1+2z)^{7-i}(1-4z)^i,\qquad t=0,1,2 .
$$
For a real code satisfying (KL), $\sum_i d_{ti}p_i=0$ for $t=0,1,2$. Indeed the Weyl exchange expansion expresses each sum as a sum of squared Frobenius norms of the traceless compression to the code space of weight-$t$ errors; every such compression vanishes by (KL). Set
$$
C=(-2,-3,3,-8,2,6,-4,-5).
$$
For each of the eight coordinates the certificate verifies pointwise
$$
C_i>5281\,B_i+1.9114\,d_{0i}+0.03772\,d_{1i}-0.02426\,d_{2i}, \tag{7}
$$
the four terminating decimals being read as the corresponding rationals. Multiplying (7) by $p_i\ge0$, summing, and using $\sum_i d_{ti}p_i=0$ and $\sum_i B_i p_i\ge0$ gives $\sum_i C_i p_i\ge0$, which is exactly (1). This proves Theorem 1. $\square$

No step in this proof uses an external finite-copy endpoint certificate. The derivation from (KL) to Section 3.3 is analytic; the finite algebra in (6) and (7) is exact.

## 4. Excluding the two candidates

Both candidate distributions are formal swap profiles, not asserted to arise from any code. Write $128p$ for the integer vector $128(p_0,\dots,p_7)$.

| candidate $128p$ | left side of (1), times $128$ | right side of (1), times $128$ | formal $E_7$ | verdict |
|---|---:|---:|---:|---|
| $(26,21,51,9,18,1,1,1)$ | $195$ | $196$ | $-1/2$ | excluded here, new decision |
| $(37,28,48,1,9,2,2,1)$ | $174$ | $179$ | $-1$ | excluded again, earlier decision rechecked |

For the first vector the left side evaluates to $3\cdot51+2\cdot18+6\cdot1=195$ and the right side to $2\cdot26+3\cdot21+8\cdot9+4\cdot1+5\cdot1=196$. For the second the corresponding values are $174$ and $179$. Both violate (1), so neither distribution can be the swap distribution of a code satisfying (KL). The first exclusion is new; the second independently reproduces the decision of `SevenSiteConditionalEncoding.md`.

Because Theorem 1 is linear in $p$ and holds for every admissible code, it also holds for any convex mixture of swap distributions of such codes. Consequently the contradiction covers every encoding with one of the two profiles and every mixture of encodings that realises such a profile.

The coefficient vector $C$ has maximum $6$ and minimum $-8$, hence range $14$. For two probability vectors $p$ and $q$ with total variation distance $\mathrm{TV}(p,q)=\tfrac12\sum_i|p_i-q_i|$ and with $\sum_i(p_i-q_i)=0$,
$$
|\Delta(p)-\Delta(q)|=\Big|\sum_i C_i(p_i-q_i)\Big|\le 14\,\mathrm{TV}(p,q).
$$
Since $\Delta(p^\star)=-1/128$ for the new candidate while $\Delta(q)\ge0$ for every achievable $q$, the total variation distance from the new candidate to the convex set of achievable swap distributions is at least $1/(128\cdot14)=1/1792$.

## 5. A Schmidt-number certificate

The candidate exclusion of Section 4 concerns swap distributions. A separate question is whether the corresponding two-copy state can be written as a mixture of rank-two code states. The following gives a negative answer for the new candidate.

Define, for the new distribution $p^\star$,
$$
T^\star=\sum_{S}\frac{p^\star_{|S|}}{\binom7{|S|}}\frac{\Pi_S}{\operatorname{Tr}\Pi_S},
\qquad
\Gamma^\star=2\bigl(T^\star F_{\rm all}\bigr)^{T_B}. \tag{8}
$$

**Theorem 2.** The operator $\Gamma^\star$ in (8) is positive, has trace one, and satisfies $\mathrm{SN}(\Gamma^\star)\ge3$, independently of the Werner conjecture.

*Proof.* In the normalised Weyl-vectorised basis the weight-$w$ eigenvalue of $\Gamma^\star$ is $2A_w/(3^7\binom7w8^w)$ with
$$
A=\left(1,\ \tfrac{11}{4},\ \tfrac{57}{4},\ \tfrac{89}{8},\ \tfrac{1105}{8},\ \tfrac{51}{4},\ \tfrac{1211}{2},\ 308\right).
$$
All entries are positive and, counted with multiplicity, the eigenvalues sum to one, so $\Gamma^\star$ is a state. Let $\Omega=\sum_x|xx\rangle$ be the unnormalised maximally entangled vector. The same exchange expansion gives $\langle\Omega|\Gamma^\star|\Omega\rangle=2$.

Suppose $\Gamma^\star=\sum_k\lambda_k |X_k\rangle\langle X_k|$ with $\lambda_k>0$, $\sum_k\lambda_k=1$, and every $|X_k\rangle$ of Schmidt rank at most two, normalised with coefficient matrix $X_k$. Then $|\operatorname{Tr}X_k|\le\|X_k\|_1\le\sqrt2\|X_k\|_F=\sqrt2$. Taking the expectation on $\Omega$ forces equality in both inequalities for every $k$. Equality in the trace bound and in the Schatten bound characterises $X_k$ as a phase times $P_k/\sqrt2$ for a rank-two orthogonal projector $P_k$. Hence every term of the decomposition is of the form $(P_k/2)^{\otimes2}$ after undoing the transpose and the multiplication by $F_{\rm all}$.

For such a projector define
$$
G_w=\tfrac12\sum_{\operatorname{wt}(D)=w}
\left\|U^\dagger D U-\frac{\operatorname{Tr}(U^\dagger D U)}{2}I_2\right\|_F^2\ \ge0 . \tag{9}
$$
The new candidate has $G_1=G_2=0$. The quantities $G_w$ are linear in the swap distribution, so every positive-weight code component of the alleged decomposition also has $G_1=G_2=0$ and therefore satisfies (KL). Each component obeys Theorem 1, and hence so does the mixture, contradicting $195<196$ from Section 4. Therefore no such Schmidt-rank-two decomposition exists. $\square$

This is a lower bound only; the exact Schmidt number is not determined. The same construction applies to earlier candidates with their own weight vectors, and the argument uses neither a finite-copy Werner endpoint result nor any permutation symmetry of a physical code. Comparable spectral certificates for the two-copy reductions of other candidate vectors are recorded in `SevenSiteConditionalEncoding.md`.

## 6. Free variation of the seven-position distribution

Sections 3 to 5 constrain a fixed distribution. Here all seven-position distributions compatible with a family of moment constraints are allowed to vary, and the energy is optimised over that family. Three levels of constraint must be distinguished.

### 6.1 Real codes with physical-system constraints only

Retain the complete first and second Choi copies and, in the third copy, only the reference and two physical positions. The third reference stays decoupled from all retained systems. Writing this as a permutation-moment equality allows arbitrary transpositions at the remaining five positions in the first two copies. With $g_i=e$ or $(12)$ at those five positions and arbitrary permutations at the other two, and with $t'$ obtained from $t$ by deleting the symbol $3$ from its cycle, the reference dimension two gives
$$
m_{(t^{-1}g_i)_i}=\tfrac12\,m_{((t')^{-1}g_i)_i}.
$$
One may add the equality expressing that the three two-dimensional logical spaces have no fully antisymmetric component. These equalities are imposed together with positivity of the original matrix and of the matrix obtained by transposing the whole third copy. For real seven-position codes, imposing only the three-copy matrix constraints on the physical systems gives
$$
E_7>-1.259,
$$
with exact lower bound
$$
-\frac{2165311139928177737553382308972463}
{1720320000000000000000000000000000}.
$$

### 6.2 A physical three-copy relaxation reaching minus one

If the same three-copy constraints are imposed as a relaxation on the physical systems alone, a rational data point attains $E_7=-1$. Positivity is verified by exact fractional elimination on $70$ matrix blocks for the original state and $70$ blocks for the transposed state; every block on the transposed side is positive definite. This point is a solution of the relaxation, not a code. It shows that the physical-system constraints by themselves do not force nonnegativity.

### 6.3 Retaining the reference: the strengthened bound for real codes

Keeping the reference bit permits a stronger requirement: the whole three-copy Choi matrix must be positive semidefinite, and it must remain positive semidefinite after transposing one complete copy including its reference. For every real code in the class of Theorem 1 this gives
$$
E_7\ \ge\ -\frac{5533445778299495981526801628852883}
{8601600000000000000000000000000000}\ >\ -0.644 .
$$
Certificates exist on both sides. The lower bound is a sum of nonnegative compressed quadratic forms together with the cross-copy erasure equalities and a rational residual estimate. The matching upper side is a real construction: embed the five-qubit perfect code into qutrit planes and adjoin two fixed pure-state positions; the five active sites have one-site purity one half and zero energy. The same constant is the standing lower bound reported in `CSSBound.md` for the entire real two-erasure class.

### 6.4 The minus-one-quarter point and conditional measurements

A second rational data point attains $E_7=-1/4$ under the strengthened constraints of Section 6.3. Exact elimination is reported for $140$ blocks of the original matrix and $140$ blocks of the transposed matrix, and the point satisfies the cross-copy erasure equalities of Section 6.1.

From the $153$ permutation moments of this point one reconstructs the underlying $p$ and re-tests one-site and two-site erasure measurements, nested antisymmetric projections, and seven families of PPT auxiliary-state inequalities. A single set of rational coefficients satisfies $69$ equations and $949$ inequalities of these branch checks. The connection to the three-copy certificate is the shared vector $p$. Whether each unobserved three-copy moment can also be made pointwise compatible after conditional measurements remains undetermined.

Each of these extensions is a well-defined positive matrix. If the minus-one-quarter point admitted a decomposition as a convex combination of genuine vectors $|J_U\rangle\langle J_U|^{\otimes3}$, the negative average energy would guarantee an actual counterexample. No such decomposition is known. The negative formal points establish only that the three-copy necessary conditions listed here do not imply $E_7\ge0$; they are not physical states and do not constitute a counterexample.

## 7. A spectral reduction with explicit error at arbitrary copy number

The three-copy analysis addresses a fixed length. The following reduction relates the optimisation at $n$ positions to the smallest eigenvalue of an averaged operator on a symmetric subspace, with an explicit error term.

### 7.1 Definitions and the two-sided bound

Let $n$ be the number of physical positions and $m\ge2$ the number of copies of one purification used in the test. Put $s=2\cdot3^n$ and $h_n=\bigotimes_i(2F_i-I)$. On the bosonic symmetric subspace of $m$ systems of dimension $s$, define the ordinary Hermitian operator
$$
L_{n,m}=\binom{m}{2}^{-1}\sum_{a<b}h_n^{(a,b)},
\qquad
\lambda_{n,m}=\lambda_{\min}(L_{n,m}). \tag{10}
$$
Each summand acts on two physical copies and as the identity on the reference. A normalised vector $\psi\in\mathbb C^2\otimes\mathbb C^{3^n}$ has a physical reduction $\rho_\psi$ of rank at most two. Set
$$
e_n=\min_\psi\operatorname{Tr}\bigl[(\rho_\psi\otimes\rho_\psi)h_n\bigr].
$$

**Theorem 3.** With the notation above,
$$
\lambda_{n,m}\ \le\ e_n\ \le\
\frac{m(m-1)\lambda_{n,m}+(2m+s)\bigl(5^n+2(-1)^n\bigr)}
{(m+s)(m+s+1)} . \tag{11}
$$

*Proof.* For the left inequality take the trial vector $\psi^{\otimes m}$, which lies in the symmetric subspace and has energy $\operatorname{Tr}[(\rho_\psi\otimes\rho_\psi)h_n]$; minimising over $\psi$ gives $\lambda_{n,m}\le e_n$.

For the right inequality let $\omega$ be a lowest eigenvector of $L_{n,m}$ and draw $\psi$ from the unit sphere with density $\dim(\mathrm{Sym}^m\mathbb C^s)\,\langle\psi^{\otimes m}|\omega|\psi^{\otimes m}\rangle$ relative to Haar measure. Let $\Pi$ be the projector onto the symmetric subspace of two copies including the reference. The Haar second-moment identity gives
$$
\mathbb E\bigl[|\psi\rangle\langle\psi|^{\otimes2}\bigr]
=\frac{m(m-1)\omega^{(2)}+4m\,\Pi(\omega^{(1)}\otimes I)\Pi+2\Pi}
{(m+s)(m+s+1)} . \tag{12}
$$
This follows by expanding the symmetric projector in the $m+2$ Haar moments and grouping according to whether zero, one, or two of the two output indices are contracted with input indices; equivalently one integrates over matrix units of the symmetric occupation-number representation, as listed in the companion script. Since
$$
\operatorname{Tr}_2\!\left[(I_{\rm ref}\otimes h_n)\Pi\right]
=\frac{5^n+2(-1)^n}{2}\,I,
$$
using $\operatorname{Tr}_2(2F-I)=-I$ and $\operatorname{Tr}_2[(2F-I)F]=5I$ at a single physical site, the energy mean is exactly the right-hand side of (11). As $\mathbb E$ of the energy is at least the minimum $e_n$, the bound follows. $\square$

### 7.2 Threshold at seven positions

At $n=7$ one has $s=4374$ and $5^7+2(-1)^7=78123$. If a bosonic symmetric purification extension still gives energy at most $-1/2$ at
$$
m\ge314665,
$$
then the measurement average in (11) guarantees a genuine rank-at-most-two $\rho_\psi$ with strictly negative energy, whose vectorisation is a Werner negative witness. The threshold is the smallest $m$ with $m(m-1)>2(2m+4374)\cdot78123$. No negative extension at such a high layer has been constructed; the formal three-copy points of Section 6 are far below it.

### 7.3 Equivalence at full copies

Let $m_n=n5^n$. The full-copy conjecture is equivalent to the statement that
$$
\lambda_{n,m_n}\ \ge\ -\frac{(2m_n+2\cdot3^n)\bigl(5^n+2(-1)^n\bigr)}
{m_n(m_n-1)} \tag{13}
$$
holds for infinitely many $n$. The forward implication is immediate from (11). For the converse, use the full-copy same-code reduction recorded in the appendix of the verification package: if any rank-two witness is negative at some copy number, a determinant construction for two-copy witnesses together with orthogonal tags attached to both parties' encodings yields a negative-energy same-code projector at some finite $n_0$. Adding fixed pure-state positions preserves the negative value, so $\lambda_{n,m_n}\le-\eta$ with $\eta>0$ fixed for all $n\ge n_0$. The right-hand side of (13) tends to zero, a contradiction. The same-code reduction allows the physical length to increase, which is why (13) is a spectral target with a vanishing admissible error. No estimate reaching (13) for infinitely many $n$ is known.

## 8. Exactly solved cases and obstructions

### 8.1 One and two positions

For $n=1$ and $n=2$ the smallest eigenvalue is exact:
$$
\lambda_{1,m}=\lambda_{2,m}=
\begin{cases}
-3/(m-1), & m\ \text{even},\\
-3/m, & m\ \text{odd}.
\end{cases}
$$
For one position, physical transpositions coincide with the corresponding reference-qubit transpositions on the bosonic subspace. Averaging over all replica pairs gives $(4J^2-3mI)/[m(m-1)]$, where $J$ is the total spin of the $m$ reference qubits. The minimal total spins are $0$ and $1/2$ for even and odd $m$, and both sectors occur by projecting the reference of $m$ copies of the standard two-level Bell state onto the corresponding total spin.

For two positions let $F_1,F_2$ be the physical transpositions on the same pair of replicas and $F_R$ the reference transposition. On bosonic vectors the actions of $F_1F_2$ and $F_R$ agree, and
$$
(2F_1-I)(2F_2-I)-(2F_1F_2-I)=2(I-F_1)(I-F_2)\succeq0 . \tag{14}
$$
Adjoining a fixed pure-state position attains the same expectation, giving the stated value of $\lambda_{2,m}$.

### 8.2 Failure at three positions

The pairwise comparison (14) does not extend to three positions. On two copies including the reference, the three physical transpositions and the reference transposition can all take negative signs while the global state remains symmetric. The physical contribution is then $-27$ and the comparison term is $-3$. Consequently an inductive argument based solely on (14) cannot control the general case.

### 8.3 GHZ-fixed families

Fix the last $k=n-1\ge1$ physical positions to the qutrit GHZ state $\gamma=(|0^k\rangle+|1^k\rangle+|2^k\rangle)/\sqrt3$. Restricted to this subspace, the minimum energy over genuine rank-at-most-two inputs is zero, while the minimum over symmetric extensions is
$$
\left[\frac13+\frac23\bigl(2^k+(-1)^k\bigr)\right]\lambda_{1,m}. \tag{15}
$$
Indeed equal letters of the two copies of $\gamma$ contribute $1/3$, and the different-letter direct and exchange terms contribute $2(-1)^k/3$ and $2^{k+1}/3$. The remaining single-position true energy is $2\operatorname{Tr}\rho^2-1$, which is nonnegative at rank at most two and vanishes at an equal-weight rank-two state. Hence the absolute error of an unconstrained symmetric extension can be of order $2^n/m$ on this family. This is an explicit obstruction to any uniform estimate based on low-layer spectra alone.

### 8.4 Nine positions and increasing symmetric layers

Choose a two-dimensional plane at each of nine fixed physical positions. For a true state $\rho$ the energy is $\sum_{D\in\{X,Y,Z\}^{\otimes9}}(\operatorname{Tr}\rho D)^2\ge0$. For every finite $m$, the verification package constructs a ten-vertex graph-state extension that is formally bosonic and symmetric. Retaining all reference qubits and at most two physical positions per copy, the joint marginal is maximally mixed in the corresponding qubit space, yet the energy is
$$
-\frac6{m-1}\ \mathbb E\!\left[\left(1-\frac{(m-2K)^2}{m}\right)_+\right]<0,
\qquad K\sim\mathrm{Bin}(m,1/2). \tag{16}
$$
For $m=2,3,4$ this equals $-3$, $-3/2$, and $-3/4$. The proof uses the full-weight stabiliser counts $34,34,40$ in the three logical Pauli directions and adjusts the logical axis according to the weight of the reference string. Each finite layer is constructed separately; no compatibility across layers is assumed. The derivation and an enumeration of all $1{,}024$ stabilisers accompany the package.

The construction is excluded by imposing partial-transpose positivity on a complete copy, or by imposing copy-wise encoding trace-preserving equalities. Its magnitude is also sharp in order. By the central limit theorem and convergence for bounded continuous functions, $(m-1)$ times (16) tends to $-12/\sqrt{2\pi e}$. Conversely, any permutation-symmetric extension and any physical Pauli word $D$ satisfy
$$
0\le\Big\langle\Big(\sum_a D_a\Big)^2\Big\rangle=m+m(m-1)\langle D_1D_2\rangle,
$$
so the energy in the nine-qubit space is at least $-3^9/(m-1)$. In a symmetric extension subject only to the local-marginal equalities used here, the optimal negative energy therefore has magnitude of order $1/m$ at fixed nine positions. Simply increasing the number of symmetric layers does not remove the obstruction; the physical information retained per layer is decisive.

## 9. Scope and limitations

Theorem 1 is a necessary condition for a class of physical codes. It does not give $E_7\ge0$ for all two-erasure codes, and it does not settle distillability at any copy number. Theorem 2 is a lower bound on a Schmidt number, not a construction of a state or a code. The free-variation results of Section 6 separate three regimes that must not be conflated: real codes with physical-system constraints, a relaxation on physical systems alone, and a strengthened model that retains the logical reference. A point feasible in a relaxation is not a code.

Formal moment points such as the energy-minus-one-quarter data are positive matrices satisfying finitely many equations and inequalities. They are not physical states. Their reconstruction gives a swap distribution passing $69$ equations and $949$ inequalities, but pointwise compatibility of all unobserved three-copy moments after conditioning is unresolved, and no convex decomposition into genuine Choi vectors is known. Accordingly no physical counterexample is constructed here.

External inputs are limited but should be stated. The semidefinite programs were used to discover certificates only; verification uses integer and rational arithmetic. The related conditional tests cited in `CSSBound.md` use a published finite-copy endpoint certificate that has not been recomputed locally and is an external dependency of that manuscript, not of Theorem 1. The full-copy same-code reduction quoted in Section 7.3 is an earlier result of this project, reproduced in the appendix of the verification package.

Which conjectures remain open: the general Werner distillability conjecture, nonnegativity for the full seven-position two-erasure class, the physical realisability of the minus-one-quarter point, attainment of the spectral target (13) for infinitely many $n$, and the exact Schmidt number beyond the lower bound. Priority for the inequalities, certificates, and bounds reported here has not been confirmed.

Relation to other manuscripts in this collection: `SevenSiteConditionalEncoding.md` proves the one-site conditional lemma and the first exclusion; `CSSBound.md` proves the exact lower bound for ternary CSS codes and studies four-copy extensions; `CodeDistance.md` treats concatenation; `Overview.md` situates these results in the whole collection.

## 10. Reproducibility

The verification package distributed with the Chinese source of this manuscript contains the certificates and their exact coefficients. Unzip it and run, with Python 3.10 or later and NumPy available,
```
python verify_all.py
```
The runner executes the following scripts in order and prints `All certificates passed.` on success.

| script | quantity checked | trust level |
|---|---|---|
| `third_full/verify_short.py` | inequality (6), the pointwise inequalities (7), and the spectrum of the new candidate | exact rational elimination |
| `third_full/verify.py --old` | the three-copy moment certificate for the earlier candidate | exact rational elimination |
| `third_full/verify_lower.py` | the physical-system lower bound of Section 6.1 | exact rational elimination |
| `third_full/mock_point.py` | the relaxation point with $E_7=-1$ of Section 6.2 | exact fractional elimination |
| `general_a/verify_choi_exact.py` | the $E_7=-1/4$ Choi moments of Section 6.4 | exact rational elimination |
| `general_a/verify_choi_lower.py` | the bound $E_7>-0.644$ of Section 6.3 | exact rational elimination |
| `general_a/audit_third_sos.py` | the sum-of-squares decomposition behind (6) | exact rational elimination |
| `general_a/verify_pair_plane.py` | the two-position comparison (14) | exact symbolic check |
| `boolean_progress_c/choi_point_branches.py` | the $69$ equations and $949$ inequalities of Section 6.4 from a single vector $p$ | exact rational elimination |
| `third_full/verify_rounding.py` | the dual rounding residual in (6) | exact rational check |
| `boolean_progress_c/verify_nine_replica_obstruction.py` | the construction (16) and the enumeration of $1{,}024$ stabilisers | exact enumeration and derivation |

The script `boolean_progress_c/verify_spectral_pairs.py` additionally checks the exact low-order eigenvalues of Section 8.1. The JSON files `star_dual.json`, `old_dual.json`, `strong_face_dual.json`, `mock_moments.json`, `choi_lower_gram.json`, `choi_moments.json`, and `choi_branch_certificate.json` store the exact coefficients. The optional `--build` mode of some scripts is for certificate discovery only and is not needed for checking; no optimiser and no network access are required in default mode. The note on three-copy proof details in the package lists the local bases and compression formulas, and the separate note on the nine-position symmetric extension gives the finite-layer construction. Scripts reproduce algebraic checks; they do not verify the analytic derivation from (KL) to Section 3.3, which is the part most in need of external review.

## References

- Knill, E. and Laflamme, R., A theory of quantum error-correcting codes, Phys. Rev. A 55, 900 (1997). doi:10.1103/PhysRevA.55.900.
- Shor, P. W. and Laflamme, R., Quantum analog of the MacWilliams identities for classical coding theory, Phys. Rev. Lett. 78, 1600 (1996). doi:10.1103/PhysRevLett.78.1600.
- D{\"u}r, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Huber, F. and Wyderka, N., Refuting spectral compatibility of quantum marginals, Quantum 9, 1918 (2025). doi:10.22331/q-2025-11-20-1918.
- Yu, X.-D., Simnacher, T., Wyderka, N. et al., A complete hierarchy for the pure state marginal problem in quantum mechanics, Nature Communications 12, 1012 (2021). doi:10.1038/s41467-020-20799-5.
- Anglès Munné, G., Nemec, A., and Huber, F., SDP bounds on quantum codes, arXiv:2408.10323 (2024).
- Chiribella, G., On quantum estimation, quantum cloning and finite quantum de Finetti theorems, in: Conference on Quantum Computation, Communication, and Cryptography, Lecture Notes in Computer Science 6519, Springer, pp. 9-25 (2010). doi:10.1007/978-3-642-18073-6\_2. This is the chapter attached to the finite-de-Finetti link in the Chinese source; its authorship has been checked against the DOI record.
- Petz, D., A de Finetti-type theorem with m-dependent states, Probability Theory and Related Fields 85, 65-72 (1990). doi:10.1007/BF01377629.
- Hiai, F. and Petz, D., The semicircle law, free random variables and entropy, Mathematical Surveys and Monographs 77, American Mathematical Society (2000). This is the standing Hiai-Petz reference in the project outline; its specific role in the finite-de-Finetti step has not been verified and is labelled as an unfinished search.
- A complete shared bibliography is in `REFERENCES.bib`. References on finite de Finetti hierarchies and on Weyl dimension formulas are still being collected before any external submission.
