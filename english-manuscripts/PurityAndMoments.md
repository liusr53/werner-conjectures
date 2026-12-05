# Purity amplification, four- and five-copy CHSH bounds, and Haar moments for the qutrit Werner endpoint

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. The general Werner distillability conjecture is not proved; formal moment models considered here are not physical states, and no physical counterexample is constructed.

## Abstract

For the three-level Werner state at parameter $-1/2$, we relate finite-copy nondistillability to local purity and to exact rational moment sequences. Any rank-two counterexample at $n$ copies is shown to produce one at exactly $2n$ copies with both Schmidt coefficients equal to $1/\sqrt2$; the converse follows from the rank of the witness. The endpoint is then equivalent to a two-qubit purity inequality for every two-dimensional local compression. Using a published four-copy interior certificate as an external input, we prove that inequality at four copies with strict margin $1/16-21/4979>0$ for arbitrary two-qubit local filters, and we prove the CHSH bound at five copies for orthogonal compressions from the ratio $96/47<1+2\sqrt2$. We derive Haar-moment criteria, compute $R(7,4)$ exactly and bound the four-copy diagonal moment below $63/100$, and define a geometric-copy rational sequence $g_k=\mathbb E[q(1-q)^k]$ whose nonnegativity at every order is equivalent to the endpoint. The first three orders are positive. The general conjecture remains open and priority is unclaimed.

## 1. Introduction

The endpoint question asks whether the state $K/\operatorname{Tr}K$ with $K=I-F/2$ remains nondistillable at every finite copy number, where $F$ swaps the two qutrits and $\Omega=\sum_{i=0}^2|ii\rangle$. Writing $W=K^{\Gamma_B}=I-|\Omega\rangle\langle\Omega|/2$ and $H_n=W^{\otimes n}$, the assertion is
\[
\langle x,H_n x\rangle\ge0
\quad\text{for all }n\text{ and all }x\text{ of Schmidt rank at most two}.
\tag{E}
\]
A negative value is a distillability witness; (E) is open. This manuscript collects equivalent reformulations and finite-copy results that delimit what is proved.

The operator $G=2I-|\Omega\rangle\langle\Omega|$ used in `TwoSetReduction.md` is $2W$, so signs agree throughout the collection. `TwoSetReduction.md` gives the equivalent set formulation and the Cauchy-Schwarz ratio $\Theta_N$; `ThreeCopies.md` derives the joint three-copy criterion; `GeneralCase.md` treats solvable families. None of these manuscripts, including this one, proves (E).

## 2. Setup and conventions

We keep the factor $1/2$ in $W=I-|\Omega\rangle\langle\Omega|/2$ explicit, so $K=W^{\Gamma_B}$ and the physical state is $K/\operatorname{Tr}K$. Under partial transposition a product vector $a\otimes b$ becomes $a\otimes\bar b$, and $K^{\otimes n}\succeq2^{-n}I$; this is the source of every $2^{-n}$ below. A two-dimensional local encoding is an isometric embedding $U:\mathbb C^2\to(\mathbb C^3)^{\otimes N}$ on Alice and $V$ on Bob; the compressed two-qubit operator is denoted $S$ and its normalisation by $\rho=S/\operatorname{Tr}S$. Where a filter is not isometric, we say so explicitly.

## 3. Equal Schmidt coefficients at exactly $2n$ copies

In the Schmidt basis of a rank-two witness write $u=a\otimes b$, $v=c\otimes d$ with $a\perp c$ and $b\perp d$. The diagonal entries of $H_n$ on $u$ and $v$ are at least $2^{-n}$, so the two-dimensional compression has a negative eigenvalue if and only if its determinant is negative. Set
\[
z=\frac{u\otimes v-v\otimes u}{\sqrt2}.
\]
A direct expansion gives
\[
\langle z,H_{2n}z\rangle
=\langle u,H_nu\rangle\langle v,H_nv\rangle-|\langle u,H_nv\rangle|^2 . \tag{3.1}
\]
After regrouping Alice and Bob, the two Alice vectors are $a\otimes c$ and $c\otimes a$, and the two Bob vectors are $b\otimes d$ and $d\otimes b$; both pairs are orthogonal. Therefore an $n$-copy counterexample forces (3.1) to be negative at the exact copy number $2n$, with equal Schmidt coefficients $1/\sqrt2$. The reverse implication follows because a witness of Schmidt rank two is already allowed in (E). The quantifier here is all finite $n$.

## 4. Fidelity amplification of any counterexample

For embeddings $U,V$, let $S=(U\otimes V)^\dagger K^{\otimes N}(U\otimes V)$ and $\rho=S/\operatorname{Tr}S$. Let $f_N$ be the largest overlap of $\rho$ with a two-qubit maximally entangled state, maximised over embeddings and over the target Bell state. Partial transposition maps a maximally entangled projector to $I_4/2-P$ with $P$ another maximally entangled projector, and conjugating Bob's embedding keeps it admissible. Hence Section 3 shows that a counterexample at any copy number gives a finite $N$ with $f_N>1/2$; conversely $f_N>1/2$ yields an equal-Schmidt counterexample. Encoding with $|0\rangle,|1\rangle$ on both sides gives singlet fidelity exactly $1/2$ at one copy, and appending a fixed $|0\rangle_A|1\rangle_B$ leaves the compression matrix unchanged, so $f_N$ is nondecreasing and $f_N\ge1/2$.

Suppose a compression at some $N$ has Bell overlap $f>1/2$ in adjusted local bases. Take $m$ groups and $L=2^m$. The overlap of $\rho^{\otimes m}$ with an $L$-dimensional maximally entangled state is $f^m$. Haar averaging $T\otimes\bar T$ gives
\[
f^mP_L+b(I-P_L),\qquad b=\frac{1-f^m}{L^2-1},
\]
with $P_L$ the normalised maximally entangled projector. Keeping the first two basis vectors on both sides compresses $P_L$ to $(2/L)P_2$, and the averaged successful branch has Bell infidelity
\[
\frac{3b}{2f^m/L+(4-2/L)b}\ \le\ 2(2f)^{-m}. \tag{4.1}
\]
The normalised average fidelity is the success-weighted mean over branches, so at least one deterministic $T$ attains the bound in (4.1). This branch uses only local unitaries and orthogonal projections; composed with the initial embedding it is again a two-dimensional isometry on each side. The estimate applies to any fixed initial compression.

## 5. The purity criterion and a Bell threshold

Assertion (E) is equivalent to the inequality
\[
2\operatorname{Tr}\rho^2\le\operatorname{Tr}\rho_A^2+\operatorname{Tr}\rho_B^2
\tag{1}
\]
for every $N,U,V$. If (E) holds, every two-qubit compression has positive partial transpose and is therefore separable; expanding the purity of $\sum_i p_i\alpha_i\otimes\beta_i$ and using $0\le\operatorname{Tr}(\beta_i\beta_j)\le1$ gives $\operatorname{Tr}\rho^2\le\operatorname{Tr}\rho_A^2$, and symmetrically for Bob. Conversely, Section 4 drives a counterexample arbitrarily close to a pure Bell state, for which the left side of (1) is $2$ and the right side is $1$.

With Pauli matrices $\sigma_i$ set $C_{ij}=\operatorname{Tr}[\rho(\sigma_i\otimes\sigma_j)]$. The Pauli expansion gives
\[
2\operatorname{Tr}\rho^2-\operatorname{Tr}\rho_A^2-\operatorname{Tr}\rho_B^2
=\frac{\|C\|_F^2-1}{2}.
\]
Since the standard Bell fidelity obeys $4f-1=C_{xx}-C_{yy}+C_{zz}\le\sqrt3\,\|C\|_F$, the condition $f>(1+\sqrt3)/4$ already violates (1). For a single compression, maximal Bell overlap above $1/2$ is equivalent to $\|C\|_*>1$, the standard two-qubit teleportation threshold. Section 4 shows that the gap above $1/2$, however small, can be amplified; what is missing for a proof of (E) is a lower bound on that gap.

## 6. The four-copy purity bound and arbitrary local filters

**Lemma.** If $S\succeq dI_4$, $t=\operatorname{Tr}S$, and $S^{\Gamma_B}\succeq-\varepsilon I_4$, then
\[
\operatorname{Tr}S_A^2-\operatorname{Tr}S^2\ \ge\ (d-\varepsilon)t+4d\varepsilon . \tag{2}
\]
*Proof.* The two-qubit identity $R_A=S_A\otimes I-S=(I\otimes\sigma_y)S^{\Gamma_B}(I\otimes\sigma_y)$ gives $R_A\succeq-\varepsilon I$ and $\operatorname{Tr}R_A=t$. Substituting $S=dI+(S-dI)$ into $\operatorname{Tr}(SR_A)$ and using that the trace of a product of two positive semidefinite factors is nonnegative, without any commutativity assumption, yields (2); exchanging the parties gives the other marginal. $\square$

At $N=4$ take $d=1/16$ and $\varepsilon=21/4979$, the latter derived from the published four-copy interior certificate. With $t_0=4979/10000$, the operator $(I-t_0|\Omega\rangle\langle\Omega|)^{\otimes4}$ is nonnegative on Schmidt-rank-two vectors, and with $g=(1/2)/t_0$ one checks for $j=0,\ldots,4$ that $(-1/2)^j-g(1-3t_0)^j+(g-1)\ge0$. This gives the uniform endpoint bound $-(g-1)=-21/4979$. The partial transpose of any two-qubit compression is $H_4$ compressed on $U,\bar V$, and every embedded logical vector has Schmidt rank at most two. Since $1/16>21/4979$, both sides of (2) are strictly positive.

The conclusion extends to **arbitrary** local filters with two-qubit output, including non-isometric and singular ones. Compress to two dimensions and apply $2\times2$ matrices $A,B$. With $T=(A\otimes B)S(A\otimes B)^\dagger$, $X=A^\dagger A$ and $Y=X\otimes I$, the second-adjoint identity is $\operatorname{Tr}T_A^2-\operatorname{Tr}T^2=|\det B|^2\operatorname{Tr}(S\,Y R_A Y)$. Indeed $r(M)=\operatorname{Tr}(M)I-M$ obeys $r(BMB^\dagger)=|\det B|^2B^{-\dagger}r(M)B^{-1}$ for invertible $B$, and singular cases follow by continuity. As $\operatorname{Tr}_B R_A=\operatorname{Tr}_B S=S_A$, one has $\operatorname{Tr}(S Y R_A Y)\ge(d-\varepsilon)\operatorname{Tr}(X^2S_A)+\varepsilon d\,\operatorname{Tr}(Y^2)\ge0$. Normalisation divides both sides by the same squared success probability.

**Corollary.** After four copies and any such filter, the successful branch satisfies $\|C\|_F^2\le1$ and cannot violate CHSH: the optimal two-qubit CHSH value exceeds $2$ only if the squares of the two largest singular values of $C$ sum to more than $1$, while all three are controlled here. Weak negative-partial-transpose compressions at four copies are not excluded.

## 7. Five-copy orthogonal compression and the CHSH boundary

Let $S\succeq dI$, $S^{\Gamma_B}\succeq-\varepsilon I$ with $d>0$. If $\varepsilon/d\le1+2\sqrt2$, the normalised $S$ cannot violate CHSH. After a local unitary makes the real correlation matrix $C$ a signed diagonal form, a bilateral Pauli twirl preserves $C$ and the two spectral bounds. For the resulting Bell-diagonal weights $p_1,\ldots,p_4$ with $p_1$ largest: if $p_1\le\sum_{i>1}p_i$ the state is separable; otherwise $e=p_1-\sum_{i>1}p_i\in(0,2\varepsilon]$, because the smallest partial-transpose eigenvalue is $-e/2$. Split the weights as $(3d+e,d,d,d)$ plus $(\sum_{i>1}(p_i-d),\,p_2-d,\,p_3-d,\,p_4-d)$. The second term is positive, has largest weight equal to the sum of the other three, and is separable after normalisation. The first term has three correlation singular values $(2d+e)/(6d+e)$; under the hypothesis the sum of squares of the two largest is at most $1$. A convex mixture of the two satisfies every CHSH inequality.

Tomar's five-copy interior point is $t_0=47/100$. Checking the six spectral values $j=0,\ldots,5$ as above gives $\varepsilon=3/47$; a physical state has $d=1/32$, hence
\[
\varepsilon/d=96/47<1+2\sqrt2 .
\]
The five-copy conclusion covers arbitrary two-dimensional orthogonal compressions on either side. General non-isometric filters change the spectral margin used here and are not covered by this argument.

## 8. Where three direct strategies fail

First, expanding $K=\tfrac12I+P_-$ into local antisymmetric projectors and proving purity for each term separately cannot work: on one copy and a common two-dimensional plane on both sides, $P_-$ compresses to a pure singlet, which violates (1). Any such proof must use the cross terms. Second, extremal eigenvalues alone are insufficient. All compressions lie in $[2^{-N},(3/2)^N]$, which yields only $1-f_N\ge3/(3^N+3)$; adding the constraint that product-vector expectations are at most $1$ still allows the abstract two-qubit matrix $2^{-N}I_4+P_{\rm Bell}$, whose Bell infidelity is $3/(2^N+4)$. That matrix is a spectral counterexample but is not realised as a Werner compression. An exact check for repeated coding on $|0^N\rangle,|1^N\rangle$ gives singular values $(1,1,2^N-1)/(2^N+1)$; the nuclear norm is identically $1$ and the sum of squares tends to $1$. Third, induction on Bell fidelity from one copy to two fails for general states. For $\tau=\tfrac45|01\rangle\langle01|+\tfrac15|\Phi^+\rangle\langle\Phi^+|$ the Pauli diagonal is $(1/5,-1/5,-3/5)$ and the maximal Bell fidelity is $2/5$, yet both sides retain only $|01\rangle,|10\rangle$ in $\tau^{\otimes2}$; the nonzero compression is $\tfrac1{50}|\Phi^+_{\rm logical}\rangle\langle\Phi^+_{\rm logical}|$, with normalised fidelity exactly $1$. An inductive proof must use the tensor structure special to the Werner state.

## 9. Haar moments and a shifted-moment criterion

Let $D=3^n$, $s=2D$, and $\mathcal T(X)=\operatorname{tr}(X)I-X/2$. For a Haar unit vector $\psi=\sum_a|a\rangle x_a$ in $\mathbb C^2\otimes\mathbb C^D$ define
\[
Z_\psi=(\mathrm{id}_2\otimes\mathcal T^{\otimes n})(|\psi\rangle\langle\psi|),
\qquad
R_{k,n}=s^{-1}\mathbb E\operatorname{Tr}(I-Z_\psi)^k .
\]
Taking $V|a\rangle=\bar x_a$ gives $Z_\psi=(V^\dagger\otimes I)H_n(V\otimes I)$ with $\|V\|\le1$, so $-I/2\preceq Z_\psi\preceq I$. Any rank-two witness is tested by such a compression followed by Bob and an ancillary qubit, up to a positive scale; for fixed $n$, (E) is equivalent to $Z_\psi\succeq0$ for all $\psi$.

Put $z_n=\min_\psi\lambda_{\min}(Z_\psi)$ and $M_n=1-z_n$. One has $z_n\le0$ by taking one ancilla component to zero, and appending $|0\rangle_A|1\rangle_B$ preserves the test value, so $z_n$ is nonincreasing. For every integer $k\ge1$,
\[
\frac{M_n^k}{s\binom{s+k-1}{k}}\le R_{k,n}\le M_n^k . \tag{3}
\]
Choose the Bob test vector $\beta$ attaining the joint minimum; for fixed $\beta$, $1-\langle\beta,Z_\psi\beta\rangle$ is a positive semidefinite quadratic form with largest eigenvalue $M_n$. If $w$ is its unit eigenvector, this form dominates $M_n|\langle w,\psi\rangle|^2$; Jensen for the spectral measure and $\mathbb E|\langle w,\psi\rangle|^{2k}=\binom{s+k-1}{k}^{-1}$ give (3). With $k_n=n3^n$, (3) and a binomial bound imply
\[
\lim_{n\to\infty}R_{k_n,n}^{1/k_n}=1-\inf_n z_n ,
\]
so (E) is equivalent to $R_{k_n,n}\le1$ for infinitely many $n$.

The signed moment $L_{k,n}=(5/2)^{-n}\mathbb E\operatorname{Tr}[Z_\psi(I-Z_\psi)^k]$ is also a criterion. Padding a finite counterexample value $-\eta$ to $n$ copies and taking a spherical cap around the minimising eigenvector gives squared overlap at least $1-\delta$ with $\delta=\eta/[2(1+\eta)]$; inside the cap $Z_\psi$ has eigenvalue at most $-\eta/2$ with Haar probability $\delta^{s-1}$. Positive eigenvalues contribute at most $s/(k+1)$ before normalisation, while the negative contribution is at most $-(\eta/2)\delta^{s-1}(1+\eta/2)^k$. At $k=k_n$ the negative term dominates.

## 10. Exact low-order contractions and the four-copy diagonal moment

Set $Y=(2/5)^nZ_\psi$, let $\gamma=(1\,\dots\,j)$ be the long cycle, let $\gamma_S$ permute $S\subseteq[j]$ in its natural cycle and fix the complement, and write $c(\pi)$ for the number of cycles. For $j\ge1$,
\[
v_{j,\pi}=\sum_{S\subseteq[j]}(-1)^{|S|}2^{j-|S|}
\,3^{c(\pi^{-1}\gamma_S)+\mathbf 1_{S=\varnothing}},
\qquad
\mathbb E\operatorname{Tr}Y^j=
\frac{\sum_{\pi\in S_j}2^{c(\pi^{-1}\gamma)}v_{j,\pi}^{\,n}}
{s(s+1)\cdots(s+j-1)\,5^{nj}} .
\]
The Haar integral writes the average of $j$ pure-state projectors as all permutations divided by the rising factorial. Tracing the ancillary qubit leaves $c(\pi^{-1}\gamma)$ loops, and each physical position applies $(2\operatorname{Tr}(\cdot)I-\mathrm{id})/5$. Choosing the positions that take the identity map connects the physical traces into $\gamma_S$; the empty set contributes one independent output trace. Each free index loop contributes $3$ and the positions are independent. A separate matrix-unit expansion checked every permutation for $j\le4$.

At $n=4$,
\[
R_{7,4}=\frac{36756706816687804831}{221556046698098196480},
\qquad
R_{324,4}\le(1+21/4979)^{317}R_{7,4}<0.630 .
\]
The high-order bound uses the four-copy interior input of Section 6 and cannot by itself decide the four-copy endpoint.

Low orders can actively mislead. Replace the coefficient $1/2$ by $b=3/5$: the single-copy normalised two-level Bell witness has expectation $-1/5$ on $I-b|\Omega\rangle\langle\Omega|$, corresponding to a smallest eigenvalue $-1/10$ in the $Z$ picture. With $\kappa=(3-b)^n$ and $h=1+8(b/(3-b))^2$, the two-permutation second moment is
\[
t_2=\mathbb E\operatorname{Tr}(Z/\kappa)^2=\frac{2D+4h^n}{2D(2D+1)} .
\]
Although the spectrum of $Z$ lies in $[-0.8,1]$ and $\operatorname{Tr}Z=\kappa$, the mean-value estimate
\[
\big|\kappa^{-1}\mathbb E\operatorname{Tr}[Z(I-Z)^k]-1\big|
\le k(1.8)^{k-1}\kappa t_2
\]
tends to zero for fixed $k$, even for $k=o(n)$. This separates fixed low-order moments from orders able to detect every counterexample.

## 11. A rational criterion with no explicit copy number

Let $m=0,1,\ldots$ with probability $2^{-m-1}$. Conditioned on $m$, draw four independent vectors $u_0,u_1,v_0,v_1$ whose coordinates of each full ternary word are independent uniform complex unit-disk values divided by $\sqrt{3^m}$, and set $x=(u_0\otimes v_0+u_1\otimes v_1)/2$, $q=\langle x,H_m x\rangle$, with $H_0=1$. All vectors have norm at most one, so $-1/2\le q\le1$. Any negative witness at a given copy number can be scaled by a common small constant into the corresponding product disks, preserving $q\le-\eta$ on a neighbourhood of positive probability.

Define $g_k=\mathbb E[q(1-q)^k]$. Then (E) is equivalent to
\[
g_k\ge0\quad\text{for every }k\ge0 .
\]
Moreover $g_{k+1}=g_k-\mathbb E[q^2(1-q)^k]$ is nonincreasing. If (E) holds, dominated convergence gives $g_k\to0$; if it fails, the negative neighbourhood contributes at most $-p\eta(1+\eta)^k$ while the nonnegative region is bounded, so $g_k\to-\infty$.

Each $g_k$ is a rational number computed from matrix elements of the single-copy $W$. Expanding $\mu_j=\mathbb E q^j$ gives $4j$ coordinates tagged by vector type and conjugation status. The joint cumulant partition formula applies because a block may contain only coordinates of one vector type and one word, with equal numbers conjugated and unconjugated; a block with $h$ pairs has cumulant $\kappa_h$ determined recursively by the disk moment $1/(h+1)$. If a partition $\pi$ has $\ell\le2j$ blocks, assign each block a ternary letter and set
\[
t_\pi=3^{-2j}\!\!\sum_{\text{all }3^\ell\text{ letter assignments}}
\prod_{i=1}^j W_{a_i b_i,c_i d_i},
\qquad |t_\pi|\le1 .
\]
Independence across physical positions gives the factor $t_\pi^m$, and the geometric sum over $m$ gives $1/(2-t_\pi)$. Hence
\[
\mu_j=4^{-j}\sum_{\text{colour choices and admissible }\pi}
\frac{\prod_{B\in\pi}\kappa_{|B|/2}}{2-t_\pi},
\qquad
g_k=\sum_{j=0}^k(-1)^j\binom kj\mu_{j+1}.
\]
The first three values are
\[
g_0=\frac{3}{28},\qquad
g_1=\frac{1246124773}{14221722480},
\]
\[
g_2=\frac{2174080746631165451436308678136279151}
{29542816731120734784512392313691362880}>0 .
\]
The partition formula was checked independently by direct polynomial integration at $m=0,1$ through degree three and at $m=2$ through degree two. The first two moments also have closed forms at every $m$: writing $q_m$ for the conditioned value,
\[
\mathbb E q_m=\tfrac18(5/6)^m,\qquad
\frac{\operatorname{Var}(q_m)}{(\mathbb E q_m)^2}
=r_m=\tfrac13(1/3)^m+(11/75)^m-\tfrac49(3/25)^m .
\]
One-sided Chebyshev gives $\Pr(q_m\le0)\le r_m/(1+r_m)$. This sampler has support for arbitrary cross-copy encodings, yet the probability of drawing a negative value decays exponentially in $m$. What is missing is a uniform lower bound preventing the monotone sequence $g_k$ from crossing zero.

## 12. Pauli-correlation determinant and repetition-family checks

The script `pauli_correlation.py` compares two exact evaluations of the determinant of $4\rho^\Gamma$ for a two-qubit state with trace $t$, zero local Bloch vectors and real correlation matrix $C$: the quartic expression
\[
(t^2-\|C\|_F^2)^2-4\sum_{(a,b),(i,j)}(c_{ai}c_{bj}-c_{aj}c_{bi})^2+8t\det C
\]
and a direct determinant built from the Pauli action matrices. It checks $256$ cases with Gaussian-integer data (trace in $1,\ldots,9$, entries in $-6,\ldots,6$), all with exact equality. It further checks $20$ rational repetition families indexed by $n=1,\ldots,20$, with $a=1/2^n$ and diagonal entries $(\pm a/(1+a),\pm a/(1+a),(a-1)/(a+1))$; each has $\sum|\lambda_i|=1$ and vanishing quartic and logical determinants. At $n=2$ the singular values are $1/5,1/5,3/5$, with squared sum $11/25>1/3$, and for every $n>1$ the squared sum exceeds $1/3$. These are exact algebraic checks of the Pauli-correlation boundary, not physical states or counterexamples to (E).

## 13. Search correction and distinct-centre check

An earlier report of $2{,}789{,}943$ pairs of same-centre Hamming-layer unions was overstated as general evidence. All those indicators lie in the tensor product of one local two-dimensional plane at every position, and the compression of $W$ to Alice's plane is already positive semidefinite at one site; the nonnegativity therefore has a direct analytic explanation at every length. The enumeration only tests the integer realisation. Using distinct centres $0^n$ and $1^n$, the verification package checks $2{,}794{,}000$ mask pairs for $4\le n\le10$ exactly and finds $14$ saturations and no negatives. This also establishes only the result for that particular family. Sections 3 to 11 are independent of both searches.

## 14. Scope and limitations

Assertion (E), the four-copy endpoint, and the five-copy endpoint themselves remain unproved. What is still missing is a purity bound for arbitrary cross-copy two-dimensional encodings, the corresponding asymptotic fidelity bound, or a moment estimate along an unbounded copy sequence. The equivalences in Sections 3, 5, 9 and 11 are derived in this manuscript; distillation, the two-qubit correlation thresholds and the interior certificates are taken from the cited literature.

The four-copy interior certificate at $t_0=4979/10000$ and the five-copy one at $t_0=47/100$ are **external SDP inputs** from Tomar's public release. The verification package recomputes the finite spectral values and the rational inequalities derived from them; it does not independently re-solve the original semidefinite programmes. Formal moment models, including the geometric-copy construction of Section 11, are not physical states. No physical counterexample is constructed, and priority for the statements and numbers reported here is unconfirmed.

## 15. Reproducibility

The verification package `Werner-纯度与矩判据验证包` accompanies the Chinese source. With Python 3 and NumPy, run `python run_all.py`. The individual checks are:

- `werner_purity_amplification.py` verifies the isotropic projection and the bound (4.1), the four- and five-copy spectral comparisons and purity identities, including singular filters. Trust level: exact rational arithmetic and small exact matrix identities; no optimiser.
- `werner_permutation_moments.py` performs permutation contractions, the order-$j\le4$ matrix-unit cross-check, the four-copy high-order moment and the assertion $R(7,4)=36756706816687804831/221556046698098196480$ with the upper bound below $63/100$. Trust level: exact rational arithmetic; the interior value $21/4979$ is an external input.
- `verify_geometric_disk.py` computes the geometric-copy moments through degree three, compares them with direct integration at $m=0,1,2$, and prints $g_0,g_1,g_2$. Trust level: exact rational arithmetic.
- `pauli_correlation.py` runs the $256$ Gaussian-integer determinant comparisons and the $20$ rational repetition families. Trust level: exact integer and rational arithmetic.
- `werner_distinct_centers.py` enumerates the distinct-centre Hamming-layer masks for $4\le n\le10$ and reports $2{,}794{,}000$ pairs and $14$ saturations. Trust level: exact integer enumeration within that family.

## References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Horodecki, M. and Horodecki, P., Reduction criterion of separability and limits for a class of distillation protocols, Phys. Rev. A 59, 4206 (1999). doi:10.1103/PhysRevA.59.4206.
- Bennett, C. H., Brassard, G., Popescu, S., Schumacher, B., Smolin, J. A., and Wootters, W. K., Purification of noisy entanglement and faithful teleportation via noisy channels, arXiv:quant-ph/9511027.
- Horodecki, R., Horodecki, M., and Horodecki, P., Teleportation, Bell's inequalities and inseparability, Phys. Lett. A 222, 21--25 (1996). doi:10.1016/0375-9601(96)00639-1.
- Horodecki, R., Horodecki, P., and Horodecki, M., Violating Bell inequality by mixed spin-1/2 states: necessary and sufficient condition, Phys. Lett. A 200, 340 (1995). doi:10.1016/0375-9601(95)00214-N.
- Masanes, L., Asymptotic violation of Bell inequalities and distillability, Phys. Rev. Lett. 97, 050503 (2006). doi:10.1103/PhysRevLett.97.050503.
- Tomar, A., public four- and five-copy interior certificates, Zenodo 23992387. doi:10.5281/zenodo.23992387. Used as external SDP input.

A complete bibliography is in `REFERENCES.bib`. Bibliographic details for every reference above were recovered from the publisher or arXiv record; the directed prior-art search for an exact published version of the equivalences here remains unfinished.
