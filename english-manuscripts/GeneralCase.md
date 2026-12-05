# General-case bounds, solvable families, and the four-copy boundary for the qutrit Werner endpoint

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. This manuscript uses an external finite-copy certificate and does not resolve the Werner distillability conjecture.

## Abstract

We study the endpoint question for the three-level Werner state at $\alpha=-1/2$: whether $Q_n(C)\ge0$ for every coefficient matrix $C$ of Schmidt rank at most two at every finite copy number $n$. We report four kinds of restricted result. First, a one-site separable-extension theorem: a position can be removed whenever $\|\Pi_i\Phi\|^2\le2/3$, reducing an arbitrary length to at most three copies via the published endpoint result. Second, a four-copy quantitative bound $-209/49790<m_4(1/2)\le0$, which depends on Tomar's interior certificate; the 4,893 certificate blocks were not recomputed locally, and only the archived log, the normalisation convention, and the rational spectral comparison were checked. Third, infinite solvable families: classical ternary codes of minimum distance exceeding $n/2$, tensor products of internal entangled pairs with threshold $r_*\approx0.54504187378$, and stabiliser tree postselection whose five-input enumeration gives $254{,}826$ outputs and maximum Strange fidelity $27/53<3/5$. Fourth, the four-copy operator $\Gamma_*$ has Schmidt number exactly three and stays positive under every nonzero one-sided singular filter. The general Werner conjecture remains open, and no physical counterexample is constructed.

## 1. Introduction

Let $F$ swap two qutrits and $\rho_\alpha=(I+\alpha F)/(9+3\alpha)$. The endpoint question asks whether
\[
Q_n^{t}(C)=\langle\operatorname{vec}C,\,(I-3tP)^{\otimes n}\operatorname{vec}C\rangle\ge0,
\qquad P=|\Phi\rangle\langle\Phi|,\quad \Phi=\tfrac1{\sqrt3}\sum_{a=0}^2|aa\rangle ,
\]
holds for every finite $n$ and every $C\in M_{3^n}(\mathbb C)$ of Schmidt rank at most two, where $t=-\alpha$ and the endpoint is $t=1/2$. A strictly negative value at finite $n$ would give a distillable state, by the finite-copy criterion of Dür et al. The conjecture that no such value exists is still open. The previous one-sided five-word theorem, covering $108$ classes at arbitrary $n$, is reported in `FiveWordTheorem.md`; the four-copy problem that remains allows both sides to use the full $81$-dimensional space.

We prove a local-support deletion theorem that works at any length (Section 3), record the four-copy quantitative bound and the exact boundary of the one-sided filter method (Section 4), and establish two solvable infinite families (Sections 5 and 6). We do **not** prove the endpoint for an arbitrary two-dimensional plane whose vectors use all $81$ basis words, we do not construct a negative witness, and we do not settle priority. The four-copy bound depends on an external certificate, whereas the deletion theorem, the solvable families, and the filter obstruction are derived from the conventions fixed below. Related manuscripts cover the spectral reduction (`ThreeCopies.md`), the seven-site conditional inequality (`SevenSiteConditionalEncoding.md`), the CSS lower bound (`CSSBound.md`), and the four-/five-copy CHSH conclusions (`PurityAndMoments.md`).

## 2. Notation and normalisation

Throughout $\Omega=|00\rangle+|11\rangle+|22\rangle$ is **unnormalised**, $\Phi=\Omega/\sqrt3$, and
\[
W=I-\tfrac12|\Omega\rangle\langle\Omega|,\qquad G=2W=2I-|\Omega\rangle\langle\Omega|,\qquad H_n=G^{\otimes n}.
\]
On one pair, $W$ has eigenvalue $-1/2$ on $\Phi$ and $+1$ on the eight orthogonal Bell vectors, so $G$ has eigenvalues $-1$ and $+2$. Writing $F_i$ for the swap on site $i$, $K_n=(I-F/2)^{\otimes n}$ and $W^{\otimes n}=K_n^{\Gamma_B}$, where $\Gamma_B$ is partial transposition on Bob. Energies are computed with $G$ or $H_n$; passing to the normalised $2^{-n}H_n$ divides every value by $2^n$ and does not change a sign. We take $\|C\|_F^2=1$. Tomar's certificate uses $\|C\|_F^2=1/2$; every quoted external bound is converted back to unit Frobenius norm. The partial trace on one site acts on a bipartite support $S_i\subset\mathbb C^3\otimes\mathbb C^3$ with projection $\Pi_i$, and $s_i=\|\Pi_i\Phi\|^2$; note $\|\Pi_i\Omega\|^2=3s_i$, which differs from the Bell outcome probability $\langle\Phi|\rho_i|\Phi\rangle$. For a word set $X\subset\{0,1,2\}^n$ we write $\delta$ for the minimum Hamming distance. Schmidt rank refers to $C$ across Alice and Bob; Schmidt number refers to a bipartite density operator.

## 3. Local-support separable extension at arbitrary length

**Theorem 1.** For a fixed position $i$ there exists a positive separable operator whose compression to $S_i$ equals $W$ if and only if $s_i\le2/3$. If all but $r$ positions satisfy this condition, the endpoint expectation of $\psi$ is a nonnegative sum of $r$-copy expectations whose Schmidt ranks are at most that of $\psi$. Combined with the published three-copy endpoint result, $r\le3$ gives the endpoint at every total copy number.

*Proof.* Put $\eta=\Pi_i\Omega$. The compression of $W$ to $S_i$ is $I_{S_i}-|\eta\rangle\langle\eta|/2$, and its expectation along $\eta$ is $\|\eta\|^2(1-\|\eta\|^2/2)$, negative when $\|\eta\|^2>2$; no positive compression can match it. When $\|\eta\|^2\le2$, set $R_i=I-\tfrac12|\eta\rangle\langle\eta|$ on the full nine-dimensional space (with $R_i=I$ if $\eta=0$), so that $R_i=(1-c)I+c(I-|v\rangle\langle v|)$ with $v=\eta/\|\eta\|$ and $c=\|\eta\|^2/2$. To see that $I-|v\rangle\langle v|$ is separable, write $v=\sum_j d_j|jj\rangle$ with $d_j\ge0$, $\sum_jd_j^2=1$, average the outer product of
\[
\big(\sqrt{d_k}|j\rangle+e^{i\theta}\sqrt{d_j}|k\rangle\big)
\otimes
\big(\sqrt{d_k}|j\rangle-e^{-i\theta}\sqrt{d_j}|k\rangle\big)
\]
over $\theta=0,\pi/2,\pi,3\pi/2$ for each $j<k$, and add $1-d_jd_k$ on each $|jk\rangle\langle jk|$. The resulting diagonal coefficients are $1-d_j^2$ and the $|jj\rangle\langle kk|$ coefficients are $-d_jd_k$, giving exactly $I-|v\rangle\langle v|$. This separability also follows from Gurvits and Barnum. Every vector lies in $\bigotimes_{i\in J}S_i$ tensor a remainder, so the $W$ factors on $J$ may be replaced simultaneously by the $R_i$; expanding each $R_i$ as a sum of product-vector outer products and contracting Alice and Bob separately leaves $r$-copy vectors, and local linear maps preserve the Schmidt-rank upper bound. For $r=0$ each term is a squared norm. $\square$

The criterion is concrete: if the amplitude of $|u\rangle_A|\bar u\rangle_B$ vanishes for the remaining indices, that vector lies in $S_i^\perp$ and hence $s_i\le2/3$; this occurs for $C=e_{0^n}t^\top+s\,e_{1^n}^\top$ even when $s,t$ are dense. Conversely a minimal counterexample must have $s_i>2/3$ at every position. Schmidt rank two alone gives no deletable site: in four copies let Alice prepare Bell pairs internally on positions $1,2$ and $3,4$, and let Bob do the same independently; the cross Schmidt rank is one and every $S_i$ is the full nine-dimensional space. Local support cannot by itself close the induction.

## 4. Four-copy quantitative bound and the one-sided filter boundary

Define $m_4(t)=\min_{\|C\|_F=1,\operatorname{rank}C\le2}Q_4^t(C)$. At $t_0=4979/10000$, Tomar's interior certificate gives, under $\|C\|_F^2=1/2$, a lower bound $\nu-LK\sum_f\|R_f\|_1$. The archived log records $\nu=7276831593473987963430227/633825300114114700748351602688\approx1.148082\times10^{-5}$ and a residual $LK\sum_f\|R_f\|_1<2\times10^{-12}$; restoring unit norm gives $m_4(t_0)>1/50000$. **We did not recompute the 4,893 multiplier blocks on this machine.** We checked the SHA-256 of the archived log, the stated normalisation, and the rational spectral comparison below; the block computation remains an external dependency.

For $t\in\{1/2,24895/49999\}$ set $\gamma=t/t_0$. The four Bell projections $P_i$ commute, and on the subspace with exactly $j$ hits the operator $L_4(t)-\gamma L_4(t_0)+(\gamma-1)I$ has eigenvalue
\[
(1-3t)^j-\gamma(1-3t_0)^j+\gamma-1 .
\]
For both values of $t$ the cases $j=0,1$ vanish and $j=2,3,4$ are strictly positive; all ten rational residuals are computed by `verify_bounds.py`. Hence $m_4(t)>\gamma/50000-(\gamma-1)$, and in particular
\[
-\frac{209}{49790}<m_4(1/2)\le0,\qquad m_4(24895/49999)>0 .
\]
The upper bound is attained by $(|00\rangle+|11\rangle)/\sqrt2$ on one copy tensor $|01\rangle$ on the other three. Tomar's interval-extension corollary moves the nondistillable interval to $\alpha=-24895/49999\approx-0.497910$. Quoting only the interior nonnegativity without the slack yields the weaker bound $-21/4979$. No restriction on support, phase, or symmetry is used here.

For completeness we record the related four-/five-copy correlation bounds. Any two-qubit local filter at four copies satisfies the purity bound $\|C\|_F^2\le1$ on the successful branch and therefore cannot violate CHSH; the endpoint itself may still have a weak negative partial-transpose contraction. At five copies Tomar's interior point $t_0=47/100$ gives $\varepsilon=3/47$ and $d=1/32$, so $\varepsilon/d=96/47<1+2\sqrt2$, and every two-sided two-dimensional orthogonal compression satisfies CHSH. Non-isometric filters at five copies change the spectral slack and are not covered.

Two natural inductions stop here. Splitting off one copy gives $Q_{n+1}(C)=\sum_{i,j}Q_n(C_{ij})-\tfrac12Q_n(\sum_iC_{ii})$; the blocks have rank at most two but the diagonal sum can have rank six. More strongly, set $P_d=|\Phi_d\rangle\langle\Phi_d|$, $D_d=I-P_d$, and $\tau=(P_2\otimes P_3+D_2\otimes D_3)/25$. Its partial transpose has eigenvalues $1/50,1/50,1/30,13/150$. Sharing a Bell pair in the two-level ancillas and linking each three-level ancilla to the target by a local Bell pair yields a rank-two test vector with $\tau\otimes W$ expectation $\operatorname{tr}(P_3W)/(25\cdot9)=-1/450$. Thus even assuming the previous layer operator is positive with positive partial transpose, two-block positivity fails: this is the evidence boundary for channel two-positivity as an inductive hypothesis.

The one-sided filter obstruction is sharper. With $E=(I-P)/8$, $p=10000/14937$, and
\[
\Gamma_*=(1-p)E^{\otimes4}+\frac p4\sum_{i=1}^4P_i\otimes E_{\ne i}^{\otimes3},
\]
one has $\operatorname{tr}[\Gamma_*L_4(t)]=1-3tp$, hence zero at $t_0$ and $-21/4979$ at the endpoint. The strict interior bound excludes Schmidt number at most two, while $E$ is separable as the $U\otimes\bar U$ average of $|01\rangle$, so every mixture component has Schmidt number at most three; consequently the Schmidt number of $\Gamma_*$ is **exactly three**. For every nonzero singular $D\in M_{81}(\mathbb C)$,
\[
\operatorname{tr}\big[\Gamma_*(D\otimes I)^\dagger W^{\otimes4}(D\otimes I)\big]>0 .
\]
The proof decomposes the filter space into local scalar and traceless parts, with $L_P=-\tfrac13\Pi_0+\tfrac23\Pi_1$ and $L_E=\tfrac23\Pi_0+\tfrac{13}{24}\Pi_1$; the rescaled quadratic form has exactly one negative eigenvalue $\lambda_0$ and $\lambda_1,\dots,\lambda_4>0$. Binomial inversion of $f(k)=1/\lambda_k$ gives $H^{-1}=\sum_{j=0}^4c_j\sum_{|S|=j}L_S$ with $c_1,\dots,c_4>0$, and for any unit kernel vector $v$, $F=|v\rangle\langle v|$ satisfies
\[
\langle F,H^{-1}F\rangle=-\frac{556455557095282751869375}{1991697221253252674064384}<0 .
\]
Since $\langle F,D\rangle=0$ and $H$ is positive on $F^\perp$, the claim follows. Even a rank-$80$ one-sided singular filter plus a positive semidefinite remainder cannot produce the endpoint. Filtering both sides near the identity preserves negativity by continuity, but that test already uses the endpoint operator.

The missing inequality is a cross-term estimate. With $T_n=(I-F/2)^{\otimes n}$ and orthonormal $a,c$ on Alice and $b,d$ on Bob, the endpoint is equivalent to
\[
|\langle a,d|T_n|c,b\rangle|^2\le\langle a,b|T_n|a,b\rangle\,\langle c,d|T_n|c,d\rangle .
\]
Cauchy–Schwarz pairs $(a,d)$ with $(c,b)$, not $(a,b)$ with $(c,d)$. A supplementary search over full $81\times81$ complex matrices, SVD-truncated to rank two with fixed seed $20261126$, used $12$ random starts and $12$ starts near a negative rank-three witness; none fell below $-10^{-10}$, with minimum $2.08\times10^{-14}$ and five random starts reaching the $450$-step cap. Exact controls give rank-two zero and rank-three $-1/16$. These $24$ runs are finite floating-point searches; the strict lower bound comes from the rational comparison above, not from this search.

## 5. Internal entangled pairs and the Schur complement framework

Partition Alice's $2m$ positions into $m$ disjoint pairs and write $a(s)=s_0|00\rangle+s_1|11\rangle+s_2|22\rangle$ internally.

**Theorem 2.** If Alice's two-dimensional support contains $a(s^{(1)})\otimes\cdots\otimes a(s^{(m)})$ and each pair's Schmidt amplitude ratio is independently chosen from $(r,1,1)$ with $r\ge r_*\approx0.54504187378$, or from $(4,b,c)$ with $1\le b,c\le2$, then the endpoint expectation is nonnegative on that plane. The second Alice direction and all of Bob are arbitrary, and each internal site may carry its own local unitary. Rank-one vectors are included. The $r_*$ threshold belongs to the spectral criterion defined below, not to the original inequality.

On one pair put $H=G^{\otimes2}$, $K=H^{\Gamma_B}=(2I-F)^{\otimes2}\succ0$, and view $U_a:b\mapsto a\otimes b$ as a linear map. Define
\[
A=U_a^\dagger H U_a,\qquad T=HU_a,\qquad J=TA^{-1}T^\dagger,\qquad M=J^{\Gamma_B}.
\]
This is the Schur complement framework: $A\succ0$ for $a\ne0$, and the two local conditions $K-M\succeq0$, $K+M\succeq0$ are equivalent to $\operatorname{spec}(K^{-1/2}MK^{-1/2})\subset[-1,1]$. On $m$ pairs $K$ and $M$ tensor-factorise, so normalised eigenvalues multiply and $K_{\rm tot}-M_{\rm tot}\succeq0$. Minimising over Bob's vector $v$ in the test state $a_{\rm tot}\otimes v+u\otimes b$ gives
\[
\min_v\langle a_{\rm tot}\otimes v+u\otimes b,\,
H_{2m}(a_{\rm tot}\otimes v+u\otimes b)\rangle
=\langle u\otimes\bar b,(K_{\rm tot}-M_{\rm tot})(u\otimes\bar b)\rangle\ge0 .
\]
Only product-vector nonnegativity is needed; the matrix condition is a stronger sufficient condition.

For the one-parameter family, $r_*^2$ is the unique positive real root of
\[
\begin{aligned}
P(t)={}&25t^{11}+615t^{10}+5945t^9+27832t^8+68649t^7+141050t^6\\
&+408363t^5+938040t^4+1118574t^3+522639t^2-46548t-69984 .
\end{aligned}
\]
In the physical order $A_1,A_2,B_1,B_2$ the charge $e_i-e_j+e_k-e_l$ gives $19$ blocks; $K-M$ annihilates $a\otimes B$ because $(H-J)U_a=0$, so for $r>0$ the Alice index $00$ rows and columns are deleted. Positive definiteness at $r=1$ follows from leading principal minors. After multiplying by $8(r^2+3)(r^2+1)(r^4+9r^2+12)$, all integer coefficients of $38$ block determinants are checked: only the zero-charge block of $K+M$ requires extracting $P(r^2)$, and the remaining polynomial is coefficientwise positive. Since $P$ has one sign change and $P(0)<0<P(1)$, the positive root is unique; continuity of inertia gives both spectral conditions for $r>r_*$ and, by a limit, at $r_*$. On $0\le r<r_*$ one determinant is negative.

For $a=\sum_iw_i|ii\rangle$, $A=\operatorname{diag}(d_{kl})+zz^\dagger$ with $d_{kl}=4\sum_iw_i^2-2(w_k^2+w_l^2)$ and $z_{kl}=\delta_{kl}w_k$. Setting $b=(1+2x)/(1+x)$, $c=(1+2y)/(1+y)$ with $x,y\ge0$ makes the $w_i$ bilinear in $x,y$, and every entry of $\det(A)K$ and $(T\operatorname{adj}(A)T^\dagger)^{\Gamma_B}$ has degree at most $18$ in each variable independently. Exact interpolation at the $19^2$ integer points recovers $361$ coefficient matrices; each passes $13{,}718$ positive-definiteness tests, and a nonnegative monomial-weighted sum covers the closed region, including $b=2$ or $c=2$ by limit.

The spectral criterion genuinely fails elsewhere. For the truncated Bell pair $a_0=|00\rangle+|11\rangle$ the generalised eigenvalue is $-11/9$: with $v=3|0000\rangle+|0011\rangle+2|0110\rangle+2|1001\rangle+|1100\rangle+3|1111\rangle$ one gets $v^\dagger Kv=36$ and $v^\dagger Mv=-44$, and two tensor blocks give $(11/9)^2>1$. Four copies are still provable: the number of letters equal to $2$ at each site is conserved by $K$ and $M$, giving nine blocks. Fractional elimination gives $M\le K$ on every block, $M\ge-11K/9$ where no letter $2$ occurs, and $M\ge-K/2$ on the other eight; if any site has a $2$, the normalised eigenvalue product is at most $\max(1,11/18)=1$. On the all-binary block the projection splits as $P_A\otimes P_B$, the restriction is compatible with Bob's partial transpose, and $H-J$ is the Schur residual of $2I-|\Omega_2\rangle\langle\Omega_2|\succeq0$, whose tensor power is positive and whose partial transpose preserves product-vector nonnegativity.

## 6. Ternary distance codes and stabiliser tree postselection

**Theorem 3.** Let $X\subset\{0,1,2\}^n$ have minimum Hamming distance $\delta>n/2$. If Alice's support lies in $\operatorname{span}\{|x\rangle:x\in X\}$ and Bob is arbitrary, then $H_n$ is nonnegative on every complex Schmidt-rank-two test vector. A single word follows from product-vector positivity.

*Proof.* The one-site matrix elements are $2\delta_{ac}\delta_{bd}-\delta_{ab}\delta_{cd}$, so an ordered letter pair at a mismatched coordinate is fixed and the expectation splits into mismatch patterns. For a block with mismatch set $E$ and Alice word set $L$, put $D_{xz}=C_{x,y(z)}$ for $x,z\in L$; $D$ is a submatrix of $C$ of rank at most two and every matrix element has modulus $w=2^{|E|}$. The block expectation is at least
\[
w\Big[2\sum_x|D_{xx}|^2-\Big(\sum_x|D_{xx}|\Big)^2\Big]
\ge-2w\sum_{x\ne z}|D_{xz}|^2 ,
\]
using $\sum_x|D_{xx}|\le\|D\|_*\le\sqrt2\|D\|_F$. For an off-diagonal entry $C_{x,y(z)}$ with $z\ne x$, the mismatch count is $k=|E|+d(x,z)\ge\delta$, and the unique physical block containing it supplies the positive term $2^k|C_{x,y(z)}|^2$; any borrowing block needs at most the fraction $2^{1-\delta}$. The cooperating words together with $x$ form a binary code of length $k$ and distance at least $\delta$, so the Plotkin bound $N(N-1)\delta/2\le kN^2/4$ gives $N\le2\delta/(2\delta-k)\le2\delta$. For $\delta\ge4$ the total borrowed fraction is at most $(2\delta-1)2^{1-\delta}\le1$. For $\delta=3$, $k\le5$; adding a parity bit gives $N\le4$ and total at most $3/4$. For $\delta=2$, $n\le3$ and all off-diagonal signs in non-single-word blocks are positive, so those blocks are positive semidefinite and only the unique mismatch-free block needs compensation. For $\delta=1$, $n=1$ and $|\operatorname{tr}C|^2\le2\|C\|_F^2$. $\square$

The ternary simplex code attains unbounded support: length $n=(3^k-1)/2$, $3^k$ words and $\delta=3^{k-1}$, obtained by mapping $u$ to $(\langle u,v\rangle)_v$ with one representative $v$ per nonzero $\mathbb F_3$-line. The four-position nine-word code $(i,j,i+j,i+2j)$ over $\mathbb F_3$ has amplitudes $1$ and distinct $3i+j$; every nonzero plane vector keeps at least eight words and any two columns determine the message, so under any $2|2$ split the coefficient matrix is a permutation times a diagonal and has rank at least eight, leaving no pair tensor product in the plane. The distance theorem still applies to the whole plane and arbitrary Bob support; the package separately checks $531{,}441$ matrix elements of its full compression.

For encoded Alice supports, any stabiliser code encoding one qutrit into four positions suffices with Bob arbitrary. Representing the code as a five-vertex stabiliser state and applying local Clifford operations gives a graph state; there are $3^6(3^4-1)=58{,}320$ labelled graphs with non-isolated reference and $276$ representatives after physical permutations and vertex signs. With $G=2W$ and three-dimensional stabiliser label space $S\subset\mathbb F_3^8$, the compression eigenvalue of $G^{\otimes4}$ is
\[
\frac1{27}\sum_{s\in S}(-1)^{4-\operatorname{wt}(e+s)}2^{\operatorname{wt}(e+s)} .
\]
Each graph has $27$ syndrome blocks of nine eigenvalues; among $7{,}452$ representative blocks, $7{,}305$ are positive semidefinite and the remaining $147$ satisfy $2h_1+h_2=0$ with $h_1<0$. Since a Schmidt-rank-two unit vector has probability at most $2/3$ on any Bell vector, each such block contributes at least $(2h_1+h_2)/3=0$; summing over Bob's syndrome projections preserves the conclusion. Two integer implementations reproduced the spectrum.

The Strange route aims at a negative witness. Let $A_0$ be the parity operator at the qutrit Gross phase-space origin and $\tau_m=(2I-A_0)/5$; the Strange state is its $-1$ eigenstate, its Strange fidelity is $3/5$, and its Wigner values are $-1/15$ at the origin and $2/15$ elsewhere, proportional to the Bell eigenvalues of one copy of $W$. For an $n$-to-one stabiliser code and a fixed branch with success probability $p_s>0$, the logical Werner block has eigenvalue $(15/2)^np_sW_{\rm out}(\ell)/3^{n-1}$, up to phase-space relabelling. Averaging the logical rank-two matrix $M=\operatorname{diag}(1,1,0)/\sqrt2$ over Clifford conjugations gives the sufficient condition $F_{\rm out}>3/5$ for a negative finite-copy rank-two witness. The seven published codes of lengths $5,11,17,23,29,41,47$ do not cross it under the standard zero-syndrome branch; the eleven-qutrit Golay value is $9057/23455\approx0.38614$, computed from the integer weight enumerators of Table 5.

Tree postselection closes under a finite cone. Let $K$ be the convex hull of the nine translates of $\tau_m$ and the twelve pure stabiliser states, whose Wigner tables are uniform on affine lines. For $k=1,2,3,4$ every output of $\tau_m^{\otimes k}$ lies in $K$:

| inputs | graph representatives | syndrome blocks | distinct arrays | in line cone | need one translate |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 0 | 1 |
| 2 | 5 | 15 | 14 | 12 | 2 |
| 3 | 29 | 261 | 130 | 121 | 9 |
| 4 | 276 | 7452 | 1583 | 1564 | 19 |

The last two columns count ordered nine-tuples; the $7{,}452$ figure above retains repeated syndrome blocks. Membership uses rational arithmetic and the condition $\sum_h(T-3m_h)\le T$ for total mass $T$ and minimal line masses $m_h$, with a translated vertex subtracted when needed. Translations are absorbed into syndrome and logical Weyl relabelling; a non-vanishing Choi vector of a $k'\le4$ branch is a pure stabiliser state, whose one-output edge rank is one or three, the latter corresponding to an encoded code already enumerated. Conditioned mixtures keep positive weights on elements of $K$, so the closure holds at arbitrary depth for trees whose physical leaves are disjoint. Joint operations between subtrees are outside this closure.

The Chinese source reports a five-input extension: $3^{10}$ labelled graphs on five physical vertices fall into $13$ orbits under local complementation, vertex signs and permutations; traversing all $3^5-1$ nonzero reference incidences gives $81$ syndromes per representative and $254{,}826$ outputs covering $14{,}289{,}858$ labelled graphs. These yield $12{,}952$ distinct ordered integer Wigner tables, of which $12{,}911$ lie in the stabiliser line cone and $41$ enter it after subtracting a nonnegative multiple of one translate; when the reference meets all five inputs, the largest output Strange fidelity is exactly $27/53<3/5$, allowing arbitrary syndromes and logical translations. The archived cone script covers at most four inputs; the five-input figures are source-reported and have no standalone script in this bundle.

## 7. Scope and limitations

The general Werner conjecture is open at every finite $n$, and no physical counterexample is constructed. The bound $-209/49790<m_4(1/2)\le0$ depends on Tomar's external certificate; its $4{,}893$ blocks were not recomputed locally, and this manuscript does not improve the unrestricted four-copy bound. Theorems 1–3 and the stabiliser closure cover restricted supports, internal pair products, or tree-coded subspaces; they cannot be combined into an estimate for an arbitrary two-dimensional plane using all $81$ basis words. The determinant inequality of Section 4 remains unproved for general four vectors, and the rank-three state of Section 4 shows that positive-partial-transpose ancillas alone do not supply an induction.

Formal moment models are not physical states. The PPT ancilla $\tau$ gives a negative test but no distillable state. The channel two-positivity reformulation—$\Lambda(X)=(2\operatorname{Tr}(X)I-X)/5$ and $\Lambda^{\otimes n}$ two-positive—is equivalent to the endpoint at fixed $n$ through the Choi matrix, but if the ancilla dimension is unconstrained the diamond norm is exactly $(17/15)^n$, which cannot deliver the required constant $1$. Finite searches provide only negative evidence on specified inputs: $2{,}789{,}943$ pairs of same-centre Hamming-layer unions lie in a tensor product of one local two-dimensional plane per site and have an analytic explanation; $2{,}794{,}000$ mask pairs for $4\le n\le10$ gave $14$ equalities and no negatives. Position-averaged formal candidates (`CSSBound.md`) and random-measurement deletion checks, where $\mathbb E[\lambda^2E_6]\ge G_3/378$ and the formal candidate gives $70/11>0$, are compatible with a negative seven-site formal value and do not decide it. The $24$ floating-point four-copy starts are likewise not a lower bound.

Priority for the bounds and certificates reported here has not been confirmed. Searches of arXiv, OpenAlex and the AIRR directory did not locate a theorem covering the full parameter families of Section 5; Eriksson's perturbation corollary covers only a neighbourhood of maximally entangled vectors. The five-word and four-word results are separate manuscripts, and none of this work has been peer reviewed.

## 8. Reproducibility

In the accompanying bundle `Werner-一般情形验证包`, run `python run_all.py` for exact checks and `python run_all.py --search` to add the floating-point search. Python 3.10 or later and NumPy are required; all exact scripts use only the standard library unless stated. The archived log `published_margin.log` has SHA-256 `46a297234b3c22e28efa804b916dca4316b7b177a7c9544e2b3d1785e3094de0` and reports `SLACK_CERTIFICATE_PASS` with zero failures over $4{,}893$ blocks.

| Script | Input and algorithm | Quantity checked | Trust level |
|---|---|---|---|
| `verify_bounds.py` | Archived log, `fractions.Fraction`, spectral comparison at $t=1/2,\,24895/49999$ | Ten rational residuals; bounds $-209/49790$ and $0$ | External certificate plus exact rational arithmetic; certificate blocks not recomputed |
| `verify_support.py` | Exact seven-dimensional support, separable phase average | Squared projection norm $1/33$; $81$ extension and $49$ support entries | Exact rational |
| `verify_obstruction.py`, `filter_proof.md` | Single-coordinate matrix units, binomial inversion | Five eigenvalues, four inverse coefficients, negative fraction $-556455557095282751869375/1991697221253252674064384$ | Exact rational |
| `verify_activation.py` | Rational ancilla $\tau$ | PPT eigenvalues $1/50,1/50,1/30,13/150$ and test value $-1/450$ | Exact rational |
| `verify_four_input_cone.py` | Graph orbits for $k=1,\dots,4$, line-cone criterion | $1,15,261,7452$ syndrome blocks and their cone certificates | Exact integer; reproduces the table of Section 6 |
| `verify_spectra.py` | NumPy integer arrays, $276$ graph representatives | $58{,}320$ labelled graphs; $7{,}305$ positive and $147$ rank-two blocks | Exact integer enumeration |
| `verify_strange_codes.py` | Table 5 weight enumerators of seven codes, MacWilliams transform | Zero-syndrome fidelity, e.g. $9057/23455$ at length eleven | Exact rational; enumerator data external |
| `search_four_copies.py` | 24 starts, seed $20261126$, SVD rank-two projection | Minimum $2.0759869517883445\times10^{-14}$; five starts capped at 450 steps | Floating point; not a proof |
| Five-input extension | Reported in the Chinese source | $254{,}826$ outputs, fidelity $27/53$ | Source-reported; no standalone archived script |

The five-input figures and the seven-code weight tables are external inputs, as is the Tomar certificate; the deletion theorem, the filter obstruction, the distance theorem and the $r_*$ polynomial check are derived here with exact arithmetic.

## References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Tomar, A., Exact endpoint certificate and slack analysis, Zenodo 23992387. doi:10.5281/zenodo.23992387. External certificate; 4,893 blocks not recomputed here.
- Tomar, A., Support and equality analysis, Zenodo 23992370. doi:10.5281/zenodo.23992370.
- Gurvits and Barnum, separable-ball criterion cited in the Chinese source for the separability of $I-|v\rangle\langle v|$. doi:10.1103/PhysRevA.66.062311. Full bibliographic details not yet verified.
- Bahramgiri, M. and Beigi, S., Stabilizer states and graph states for prime local dimension. arXiv:quant-ph/0610267.
- Zurel, M., Jana, S., and de Silva, N., High-threshold magic state distillation with quantum quadratic residue codes, Quantum (2026). doi:10.1088/2058-9565/aea362; preprint arXiv:2603.18560. Equations 107–110 and 117, Table 5.
- Wu and Zou, Matrix-and-tensor-product framework for Werner tensors. arXiv:2608.02647.
- Eriksson, Theorem 1 and Corollary 2, AIRR ARR-2026-16NB5DD5M18TTBET. https://airr.science/papers/ARR-2026-16NB5DD5M18TTBET/versions/v1/ARR-2026-16NB5DD5M18TTBET-v1.pdf.
- Yan, Finite-copy Werner results, Zenodo 24114803. doi:10.5281/zenodo.24114803.
- Horodecki, R., Horodecki, P., and Horodecki, M., Violating Bell inequality by mixed spin-1/2 states: necessary and sufficient condition, Phys. Lett. A 200, 340 (1995). doi:10.1016/0375-9601(95)00214-N.

A shared bibliography is in `REFERENCES.bib`. References on graph-state normal forms and high-distance code enumeration remain incomplete and must be collected before any external submission. The priority searches described in Section 7 are unfinished and are labelled as such.
