# A necessary swap-distribution inequality for seven-qutrit codes correcting two erasures

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. The result is a necessary condition for a finite-length code class and does not resolve the Werner conjecture.

## Abstract

Let $U:\mathbb C^2\to(\mathbb C^3)^{\otimes7}$ be an isometric encoding of one logical qubit into seven qutrits that corrects erasure of any two known positions. Measure the seven local swaps on two copies of the normalised code projector and let $p_j$ be the probability of exactly $j$ antisymmetric outcomes. We prove
\[
105p_7\le 3p_1+9p_3+5p_5.
\]
The proof extracts two qubit degrees of freedom from a two-erasure Knill-Laflamme condition, evaluates a rational certificate on the resulting six-site Choi branch, and averages over the marked site. The inequality excludes the exact profile $(37,28,48,1,9,2,2,1)/128$, whose formal energy is $-1$, with violation $1/64$. A second independent certificate gives $108171p_7\le2483p_1+12645p_3+12415p_5$ and is violated by $293/32$ on the same profile. We also prove that the associated two-copy state has Schmidt number at least three. Both inequalities are necessary only.

## 1. Introduction

At the endpoint $\alpha=-1/2$ of the three-level Werner family, the distillability question is equivalent to asking whether a rank-at-most-two vector can have negative expectation against $W^{\otimes n}$, with $W=I-|\Omega\rangle\langle\Omega|/2$. A quantum code gives a structured family of such vectors. If a code projector $P$ produces negative energy, concatenating with a good outer code yields a negative witness of larger distance; see `CodeDistance.md`.

We consider seven qutrits and require the code to correct any two known erasures. This is stronger than local maximally mixed conditions of low order and allows the one-site marginals to deviate from $I/3$. The main theorem gives a linear necessary condition on the local-swap distribution. The companion manuscript `CSSBound.md` proves a different lower bound for an entire CSS subclass, and `ThreeCopies.md` derives a joint criterion from three copies.

## 2. Setup and normalisation

Let $U$ be an isometry and $P=UU^\dagger$. Write $\rho=P/2$, so $\operatorname{Tr}\rho=1$. For two copies, the swap $F_i$ on site $i$ has eigenvalues $+1$ and $-1$; the operator $2F_i-I$ has eigenvalues $1$ and $-3$. Let $p_j$ be the probability that exactly $j$ of the seven measurements give the antisymmetric outcome. Then
\[
E_7=\sum_{j=0}^7(-3)^jp_j
=\operatorname{Tr}\!\left[\rho^{\otimes2}\bigotimes_{i=1}^7(2F_i-I)\right].
\]
The two-erasure condition is $U^\dagger O_SU=c(O_S)I_2$ for every operator $O_S$ supported on a set $S$ with $|S|\le2$.

## 3. Extracting two qubit degrees of freedom

Fix a site $i$ and diagonalise the one-site reduced state:
\[
U|x\rangle=\sum_{a:\lambda_a>0}\sqrt{\lambda_a}\,|a\rangle U_a|x\rangle,
\qquad U_a^\dagger U_b=\delta_{ab}I_2.
\]
The orthogonality of the $U_a$ follows from the one-site erasure condition applied to $|a\rangle\langle b|$. Applying the two-site condition to $|a\rangle\langle b|\otimes D_j$ for any remaining site $j$ gives
\[
U_a^\dagger D_jU_b=c_{ab}(D_j)I_2. \tag{2}
\]

In two copies, the global antisymmetric subspace of the logical qubit is one dimensional, spanned by $(U\otimes U)|s_L\rangle$, where $|s\rangle=(|01\rangle-|10\rangle)/\sqrt2$. Project the two copies at site $i$ onto $|s_{ab}\rangle=(|ab\rangle-|ba\rangle)/\sqrt2$ with $a<b$. Define $V|0,x\rangle=U_a|x\rangle$ and $V|1,x\rangle=U_b|x\rangle$. Then $V$ is an isometric embedding of a four-dimensional space, and the remaining vector is exactly
\[
\sqrt{\lambda_a\lambda_b}\,(V\otimes V)(|s_G\rangle\otimes|s_L\rangle). \tag{3}
\]
The label $G$ records the pair $a,b$ and $L$ is the logical qubit. The normalised conditional vector has four equal Schmidt coefficients. Equation (2) also gives $V^\dagger D_jV=C_j\otimes I_L$, so $L$ decouples from each remaining site.

The antisymmetric projector $\sum_{a<b}|s_{ab}\rangle\langle s_{ab}|$ is basis independent. Working in the eigenbasis of the one-site reduction is therefore only a proof device; branches are weighted by their outcome probabilities. If the reduction has zero eigenvalues, only positive-probability branches are kept.

## 4. A rational certificate on the six remaining sites

Put
\[
|J_V\rangle=\frac12\sum_{g,\ell}|g,\ell\rangle_{\rm ref}V|g,\ell\rangle .
\]
The reference registers $G$ and $L$ are maximally mixed. Equation (2) implies
\[
(\rho_{J_V})_{L,G,j}=(I_L/2)\otimes(\rho_{J_V})_{G,j}
\]
for every remaining site $j$. Measure swaps on the two reference qubits and the six physical sites. Let $Q_{abj}$ be the joint probability that the two reference antisymmetric indicators are $a,b$ and $j$ of the six physical swaps are antisymmetric. Since a two-copy pure state gives positive global swap, only sectors with $a+b+j$ even can be nonzero; there are fourteen. The probability that both references are antisymmetric is $1/16$. Conditioned on that event, the physical part is the normalised vector in (3), with distribution $q_j=16Q_{11j}$.

Define $H_{uvk}$ as the sum of squared correlation norms of the Choi state, with the references tested by identity or full nonidentity Pauli and the physical part by weight-$k$ qutrit Weyl operators. Reference marginals and decoupling force $H_{uv0}=0$ when $u+v>0$ and $H_{u11}=0$. The Pauli-Weyl swap identity gives
\[
H_{uvk}=\sum_{a,b,j}Q_{abj}(-3)^{au+bv}
[z^k](1+2z)^{6-j}(1-4z)^j. \tag{4}
\]

**Certificate.** The following twelve indices of $H$ and two probabilities are used:
\[
(005),(010),(011),(012),(016),(100),(102),(104),(110),(111),(113),(115),
\quad Q_{015},\ Q_{112}.
\]
Taking coefficients of these fourteen quantities across the fourteen sectors gives an integer matrix. Solving the linear system for the target
$3Q_{110}+3Q_{112}+Q_{114}-15Q_{116}$ gives a unique rational solution. All coefficients multiplying nonidentically-zero $H$ entries or the two probabilities are nonnegative. Hence
\[
15q_6\le3q_0+3q_2+q_4. \tag{5}
\]
The verification program constructs the integer matrix, substitutes every row, and checks coefficient signs. A second certificate using a different coefficient set is included in the supplement.

## 5. Averaging over the marked site

In the original $\rho\otimes\rho$, an odd number of negative swap outcomes corresponds to a global antisymmetric physical state, which is the one-dimensional vector of Section 3. Choose a site uniformly and condition on an odd total count with the chosen site antisymmetric. Let
\[
S=p_1+3p_3+5p_5+7p_7.
\]
Each sample is selected with probability proportional to its number of negative signs, so after averaging Sections 3 and 4 over the marked site,
\[
(q_0,q_2,q_4,q_6)=(p_1,3p_3,5p_5,7p_7)/S.
\]
Multiplying (5) by $S$ proves the theorem. If $S=0$ both sides vanish.

**Theorem 1.** Every two-dimensional seven-qutrit code correcting two known erasures satisfies $105p_7\le3p_1+9p_3+5p_5$.

## 6. Excluding the exact candidate

For $p^\star=(37,28,48,1,9,2,2,1)/128$, the left side of Theorem 1 is $105/128$ and the right side is $103/128$, a violation of $1/64$. Its formal energy is
\[
E_7(p^\star)=-1.
\]
The second certificate in the supplement gives
\[
108171p_7\le2483p_1+12645p_3+12415p_5,
\]
violated by $293/32$ before normalisation on the same vector. Both are necessary conditions, so the profile cannot arise from a code in the theorem.

We now record why the associated two-copy state cannot be realised by a Schmidt-rank-two mixture. For a set $S$ of positions let $\Pi_S$ project onto exact antisymmetry on $S$ and symmetry elsewhere, and define
\[
T=\sum_S\frac{p_{|S|}}{\binom7{|S|}}\frac{\Pi_S}{\operatorname{Tr}\Pi_S},
\qquad
\Gamma=2(TF_{\rm all})^{T_B}.
\]
Then $\Gamma$ is positive with trace one. In the Weyl-vectorised basis its weight-$w$ eigenvalue is $2A_w/(3^7\binom7w8^w)$ with
\[
A=(1,5,51/2,49/4,337/2,411/4,1067/2,245).
\]
One has $\langle\Omega_{3^7}|\Gamma|\Omega_{3^7}\rangle=2$, where $\Omega_D=\sum_{a=1}^D|aa\rangle$ is unnormalised. For any unit vector $X$ of Schmidt rank at most two,
\[
|\operatorname{Tr}X|^2\le\|X\|_1^2\le2.
\]
Equality forces $X$ to be a phase times $P/\sqrt2$ for a rank-two projector. Hence any rank-two decomposition of $\Gamma$ would consist of code projectors.

For a code component define
\[
G_w=\tfrac12\sum_{\mathrm{wt}(D)=w}
\left\|U^\dagger DU-\tfrac{\operatorname{Tr}(U^\dagger DU)}2I_2\right\|_F^2\ge0.
\]
The candidate has $G_1=G_2=0$. These quantities are linear in the swap distribution, so every positive-weight component in a convex decomposition also has $G_1=G_2=0$ and therefore satisfies the two-erasure condition. Each component would obey Theorem 1, and so would the mixture, contradicting the computed violation. Therefore
\[
\operatorname{SN}(\Gamma)\ge3.
\]
This argument uses no finite-copy Werner endpoint conjecture and no permutation symmetry of the code. It gives a lower bound only.

## 7. Scope and open direction

Theorem 1 is necessary, not sufficient. It does not prove $E_7\ge0$ for all two-erasure codes and does not settle arbitrary-copy Werner distillability. The second inequality is an independent necessary condition and likewise does not certify physical realisability.

Attempts to close the general proof by iterating the conditioning fail at cross-branch consistency. The formal profile
\[
p^\star=(26,21,51,9,18,1,1,1)/128,\qquad E_7=-1/2,
\]
passes the one-site and two-site conditional constraints, the logical singlet and triplet branches, and a two-layer nesting check. The two layers share one first-level table, but the probability tables need to arise from one family of matrices $U_a^\dagger D U_b$, and the positivity checks constrain only part of their statistics. No physical rank-two projector producing this distribution is known.

## 8. Reproducibility

The supplement contains four standard-library scripts. `verify_projector_odd_cut.py` solves a $14\times14$ rational system and checks signs; `verify_antisymmetric_fiber.py` verifies the second inequality; `verify_joint_residual.py` checks the joint table and PPT duals; `verify_nested_fiber.py` checks the two-layer nesting. Run `python run_all.py`.

Trust levels: the coefficient identities are exact rational eliminations, not floating-point tests. The derivation from Knill-Laflamme conditions to Section 3 is analytic and is the part most in need of external review. The scripts do not verify that derivation.

## References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Knill, E. and Laflamme, R., A theory of quantum error-correcting codes, Phys. Rev. A 55, 900 (1997). doi:10.1103/PhysRevA.55.900.
- Knill, E., Laflamme, R., and Viola, L., Theory of quantum error correction for general noise, Phys. Rev. Lett. 84, 2525 (2000). doi:10.1103/PhysRevLett.84.2525.

The full shared bibliography is `REFERENCES.bib`.
