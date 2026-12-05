# Code distance, concatenation, and the local maximally mixed reduction at the Werner endpoint

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. Every theorem below is conditional on a hypothesis that has not been established: either the existence of a rank-two counterexample at some finite copy number, or the realisability of a formal swap distribution. The general Werner conjecture is not proved, and no physical counterexample is constructed.

## Abstract

At the endpoint $\alpha=-1/2$ of the three-level Werner family, a single rank-two counterexample at finite copy number forces the existence of two-dimensional codes used identically by both parties, of growing length $N$ and distance at least $cN$, whose normalised projectors have negative energy; $c>0$ may depend on the counterexample. We construct these codes by a marked matching embedding and lift the distance with an outer-code weight enumerator; a punctured totally-singular code gives positive relative distance. We also delimit the method. At lengths four through six every qubit code detecting single-site errors has nonnegative projection energy, while a seven-site formal swap profile has nonnegative enumerators but energy $-23/3$ and no known realising subspace. A three-copy necessary inequality and an auxiliary endpoint test exclude two candidates; a third remains open. We finally prove that it suffices to test sufficiently long codes that are locally maximally mixed to order $\lfloor N/30\rfloor$, and report exact rational bounds for lengths seven to nine together with a $6007$-site formal negative example.

## 1. Introduction

At $\alpha=-1/2$ the distillability question for the three-level Werner family is equivalent to asking whether $W^{\otimes n}$ can have negative expectation on a vector of Schmidt rank at most two, for some finite $n$. A quantum code gives a structured family of such vectors: the vectorised normalised code projector has Schmidt rank exactly two when the projector has rank two. This manuscript studies what one such finite-length counterexample implies for long codes, and where the reduction stops short of a proof of the endpoint.

Three results are proved. First, a counterexample at any finite number of copies can be converted into a sequence of rank-two codes shared by both parties, with length tending to infinity, distance growing linearly in the length, and strictly negative energy. Second, the distance can be amplified explicitly by an outer qubit code whose stabilizer elements all have even weight and whose length is odd; the five-qubit perfect code gives distances at least $3^{r}$ at lengths $n_{0}5^{r}$. Third, if only nonnegativity for all sufficiently long codes satisfying a $t=\lfloor N/30\rfloor$ local maximally mixed condition can be established, then the general endpoint follows; this restricted statement is therefore an exact reformulation of the target, not an additional assumption.

We also record three obstructions. For lengths four, five and six the projection energy is nonnegative for every qubit code that detects single-site errors, so a negative witness cannot be that short. At seven sites there is a rational swap profile satisfying the standard enumerator inequalities with nonnegative coefficients and low-weight terms zero, yet with negative energy; no qutrit subspace realising it is known. Three-copy necessary conditions exclude two of the circulating formal candidates but leave a third unresolved, and a linear-relaxation example on $6007$ sites shows that vanishing low-weight enumerator coefficients cannot by themselves force nonnegativity.

Nothing here proves the general conjecture. Results are stated with their hypotheses intact, and formal data are never identified with physical states. The companion manuscript `SevenSiteConditionalEncoding.md` proves a different seven-site necessary inequality for codes correcting two erasures, and `ThreeCopies.md` develops the joint three-copy criterion and a spectral route to the full problem. A further spectral reduction through symmetric powers, with the threshold $m\ge314665$ for a seven-site model to force a genuine rank-two witness, belongs to that second route and is not used here.

## 2. Notation and normalisation

Let $F$ act on two qutrits by $F|a,b\rangle=|b,a\rangle$ and put $\Omega=\sum_{a=0}^{2}|a,a\rangle$, an unnormalised maximally entangled vector. On two qutrits set
$$
K=I-\tfrac12 F,\qquad W=K^{\Gamma_{B}}=I-\tfrac12|\Omega\rangle\langle\Omega| ,
$$
where $\Gamma_{B}$ denotes partial transposition on the second subsystem and $F^{\Gamma_{B}}=|\Omega\rangle\langle\Omega|$. The eigenvalues of $K$ are $1/2$ on the triplet and $3/2$ on the singlet, hence $K\succeq \tfrac12 I$ and $K^{\otimes n}\succeq 2^{-n}I$.

For a matrix $C$ the vector $\psi=\operatorname{vec}C$ is obtained by taking row indices as Alice and column indices as Bob; the Schmidt rank of $\psi$ is $\operatorname{rank}C$. The conjecture under study is
$$
Q_{n}(C)=\langle\operatorname{vec}C|W^{\otimes n}|\operatorname{vec}C\rangle\ge 0
\qquad(n\ge 1,\ \operatorname{rank}C\le 2).
$$

A code is an orthogonal projector $P$ of rank two on $(\mathbb C^{3})^{\otimes N}$. We write $\rho=P/2$, so $\operatorname{Tr}\rho=1$ and $\operatorname{Tr}\rho^{2}=\|\operatorname{vec}\rho\|^{2}=1/2$. Energies are computed with the unnormalised single-site operator $2W$:
$$
E_{N}(\rho)=\langle\operatorname{vec}\rho|(2W)^{\otimes N}|\operatorname{vec}\rho\rangle=2^{N}Q_{N}(\rho).
$$
For Hermitian $\rho$ one has $(|\operatorname{vec}\rho\rangle\langle\operatorname{vec}\rho|)^{\Gamma_{B}}=(\rho\otimes\rho)F_{\mathrm{all}}$, where $F_{\mathrm{all}}$ swaps the two Alice registers of $\rho\otimes\rho$.

On two qubits let $|s\rangle=(|01\rangle-|10\rangle)/\sqrt2$, let $P_{s}=|s\rangle\langle s|$ and $F_{2}=I-2P_{s}$. For $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$ the Bell projector satisfies $|\Phi\rangle\langle\Phi|^{\Gamma_{B}}=F_{2}/2=I/2-P_{s}$. For a positive two-qubit operator $S$ we write $\mathfrak f(S)=\langle s|S|s\rangle/\operatorname{Tr}S$ for its normalised singlet overlap.

For a density operator on $N$ sites, measuring $\bigotimes_{i}(2F_{i}-I)$ on two copies produces eigenvalues $1$ and $-3$ at each site. If $p_{j}$ is the probability of exactly $j$ antisymmetric outcomes, then
$$
p(u,v)=\sum_{j=0}^{N}p_{j}u^{N-j}v^{j},\qquad E_{N}=p(1,-3),
$$
and $\mathbb E(-1)^{J}=\operatorname{Tr}\rho^{2}=1/2$, so the total even and odd probabilities are $3/4$ and $1/4$.

The code distance $d$ means that every operator supported on fewer than $d$ sites obeys $POP=\lambda_{O}P$ within the code. For a qubit stabilizer code, Pauli words are taken from $\{I,X,Y,Z\}^{\otimes m}$. For qutrits let $D$ range over a Weyl basis and define
$$
A_{w}=\sum_{\operatorname{wt}(D)=w}|\operatorname{Tr}(\rho D)|^{2},\qquad
B_{w}=\sum_{\operatorname{wt}(D)=w}\operatorname{Tr}(\rho D\rho D^{\dagger}),\qquad
G_{w}=2B_{w}-A_{w}\ge 0 .
$$
Nonnegativity of $G_{w}$ follows because the two-dimensional compression $T=L^{\dagger}DL$ obeys $2\|T\|_{F}^{2}\ge|\operatorname{Tr}T|^{2}$.

## 3. A single code shared by both parties

**Theorem 1.** Suppose that for some finite $n$ a vector of Schmidt rank at most two has negative expectation against $W^{\otimes n}$. Then there are $c>0$ and, for all sufficiently large $N$, a rank-two code projector $P_{N}$ on $(\mathbb C^{3})^{\otimes N}$, used as $L_{N}\otimes L_{N}$ by both parties, with physical code distance at least $cN$ and $E_{N}(P_{N}/2)<0$. The constant $c$ may depend on the initial vector.

*Proof.* We argue in five steps; the distance assertion is completed in Sections 4 and 5.

*Step 1: the determinant.* Let $u,v$ be the two product vectors in a Schmidt decomposition of the counterexample. For product vectors in this basis the diagonal entries of $W^{\otimes n}$ equal those of $K^{\otimes n}$ and are at least $2^{-n}$, so both diagonal entries are positive. The $2\times2$ compression $T_{ab}=\langle a|K^{\otimes n}|b\rangle$, with $a,b\in\{u,v\}$, therefore has negative determinant. The antisymmetric combination $(u\otimes v-v\otimes u)/\sqrt2$ has two equal Schmidt coefficients and its expectation against $W^{\otimes 2n}$ is exactly $\det T$, hence negative.

*Step 2: two local embeddings.* Partial transposition converts the last vector into a two-qubit positive operator. Because the Bell projector transposes to $I/2-P_{s}$, there are isometric embeddings $U,V:\mathbb C^{2}\to(\mathbb C^{3})^{\otimes b}$ with
$$
S_{UV}=(U\otimes V)^{\dagger}K^{\otimes b}(U\otimes V),\qquad \mathfrak f(S_{UV})>1/2 ,
$$
the overlap being understood after trace normalisation. Here $b=2n$, and Bob's conjugation together with any change of local basis is absorbed into $U$ and $V$.

*Step 3: matching the two parties.* Use the same marked embedding on both sides,
$$
L=\frac{|0^{\ell}\rangle\otimes U+|1^{\ell}\rangle\otimes V}{\sqrt2},\qquad
M=(U\otimes V)^{\dagger}K^{\otimes b}(V\otimes U).
$$
Expanding the four marker sectors gives the exact identity
$$
4S_{LL}=S_{UV}+S_{VU}+2^{-\ell}(S_{UU}+S_{VV})+(-1/2)^{\ell}(M+M^{\dagger}) ,
$$
with $S_{LL}=(L\otimes L)^{\dagger}K^{\otimes n_{0}}(L\otimes L)$ and $n_{0}=b+\ell$. The first two terms are interchanged by swapping the parties and therefore have equal trace and equal singlet overlap; the remaining terms have norm $O(2^{-\ell})$. Consequently $\mathfrak f(S_{LL})>1/2$ for some finite and sufficiently large $\ell$.

*Step 4: energy.* Put $P=LL^{\dagger}$ and $\rho=P/2$. With the vectorisation convention of Section 2,
$$
E(\rho)=2^{n_{0}-2}\operatorname{Tr}(S_{LL}F_{2})
       =2^{n_{0}-2}\bigl(\operatorname{Tr}S_{LL}-2\langle s|S_{LL}|s\rangle\bigr)<0 .
$$

*Step 5: converse and copy count.* The vector $\operatorname{vec}(P/2)$ has Schmidt rank $\operatorname{rank}P=2$, so a negative $E$ is precisely a rank-two counterexample at length $n_{0}$. The conversion may increase the number of copies and provides no uniform minimum. $\square$

## 4. Raising the distance with an outer code

**Theorem 2.** Assume a rank-two projector $P$ with $E(\rho)<0$ at length $n_{0}$. Let an outer qubit stabilizer code have odd length $m$, even weight for every stabilizer element, and distance $d_{\mathrm{out}}$. Then the concatenated qutrit code has physical distance at least $d_{\mathrm{out}}$, and for at least one definite choice of logical rotations, applied identically by both parties, the resulting rank-two projector has negative energy.

*Proof.* Measure swaps on $\rho\otimes\rho$ and form $p(u,v)=\sum_{j}p_{j}u^{n_{0}-j}v^{j}$, so $E(\rho)=p(1,-3)$. Write $p_{\mathrm e}$ and $p_{\mathrm o}$ for its even and odd parts and set
$$
h_{+}=\frac{4}{3}p_{\mathrm e},\qquad h_{-}=4p_{\mathrm o}.
$$
Apply the same Haar unitary to both logical inputs of each inner block and average. Every two-copy swap-monitoring generator then becomes the scalar $h_{+}$ on the logical symmetric subspace, of dimension three, and $h_{-}$ on the logical antisymmetric subspace, of dimension one; the sign of the global swap determines the parity of $J$. Rotations are chosen independently for different inner blocks. If the outer code has length $m$, the averaged swap polynomial of the concatenation is exactly $p_{\mathrm{out}}(h_{+},h_{-})$.

For a qubit code state $\rho_{\mathrm{out}}$ the Pauli weight enumerator is
$$
A_{\mathrm{out}}(x,y)=\sum_{D\in\{I,X,Y,Z\}^{\otimes m}}
|\operatorname{Tr}(\rho_{\mathrm{out}}D)|^{2}x^{m-\operatorname{wt}(D)}y^{\operatorname{wt}(D)}
=p_{\mathrm{out}}(x+y,x-3y).
$$
The last equality uses $\sum_{\sigma=X,Y,Z}\sigma\otimes\sigma=2F-I$; for a stabilizer code $A_{\mathrm{out}}$ counts stabilizer Pauli words up to global phase. Evaluating at $(u,v)=(1,-3)$ means
$$
x=\frac{3h_{+}+h_{-}}{4}=E(\rho)<0,\qquad y=\frac{h_{+}-h_{-}}{4}>0 ,
$$
the sign of $y$ following because even terms are positive and odd terms negative. If $m$ is odd and every stabilizer element has even weight, each nonzero monomial $x^{m-w}y^{w}$ has odd exponent $m-w$ and is therefore negative. Hence the averaged energy is strictly negative, and at least one fixed rotation tuple attains a negative value for the actual projector.

For the distance, an operator supported on fewer than $d_{\mathrm{out}}$ qutrit sites can touch fewer than $d_{\mathrm{out}}$ inner blocks, and therefore acts trivially on the outer code; blockwise logical rotations do not affect this. $\square$

**Corollary.** The five-qubit perfect code has $A_{\mathrm{out}}=x^{5}+15xy^{4}$ and distance three. Iterating the concatenation $r$ times yields genuine negative witnesses of length $n_{0}5^{r}$ and distance at least $3^{r}$, under the sole hypothesis that a first negative witness exists.

## 5. A family with distance linear in the length

**Theorem 3.** Under the same hypothesis, there are negative witnesses of length $N$ and distance at least $cN$ with $c>0$ independent of $N$ but depending on $n_{0}$.

*Proof.* For even $M$ consider binary Pauli labels in $\mathbb F_{2}^{2M}$. Weight parity is a quadratic form whose polarisation is the symplectic commutation form, and a direct sum of Bell-pair stabilizer generators gives a totally singular subspace of dimension $M$. Choose such a subspace $H$ at random. The number of nonzero singular labels is $(2^{M}-1)(2^{M-1}+1)$, obtained by counting per site one identity label and three nonidentity labels by parity. The orthogonal group acts transitively on nonzero singular vectors, so a fixed nonzero even-weight label lies in $H$ with probability $1/(2^{M-1}+1)$; odd-weight labels never lie in $H$. If
$$
h_{2}(\delta)+\delta\log_{2}3<1 ,
$$
where $h_{2}$ is the binary entropy, a union bound over labels of weight below $\delta M$ makes the hitting probability tend to zero; $\delta=0.18$ is admissible. Hence some $H$ has minimum nonzero weight at least $\delta M$.

Shorten the code by deleting one site: keep only the stabilizers that are the identity there and remove that site. The image of $H$ on the deleted site is all of $\mathbb F_{2}^{2}$, since otherwise a Pauli supported only there would commute with all of $H$, contradicting the minimum-weight bound against $H=H^{\perp}$. The shortened stabilizer group has dimension $M-2$, the length $m=M-1$ is odd, and the code encodes exactly one qubit; its symplectic complement is the punctured image of $H$, by inclusion and equality of dimensions. The distance is at least $\delta M-1$ and all stabilizer weights remain even. Applying Theorem 2 gives length $N=n_{0}m$ and distance at least $\delta M-1$; for large $M$ one may take $c=0.17/n_{0}$. This is an equivalent reduction of the original problem for all complex rank-two witnesses: if every rank-two code correcting one known erasure had $E(P/2)\ge0$ at every length, the conjecture would follow. $\square$

## 6. Fixed-length identities and a seven-site formal obstruction

**Theorem 4.** For qubit codes of length $n=4,5,6$ detecting all single-site errors the projector energy is nonnegative. In terms of the enumerators of Section 2,
$$
\begin{split}
E_{4}&=3-\tfrac23 G_{1}+64p_{4},\\
E_{5}&=-\tfrac{16}{9}G_{1}+\tfrac29 G_{2}+48p_{3}+32p_{4},\\
E_{6}&=-\tfrac{20}{9}G_{1}+\tfrac29 G_{2}+48p_{3}+32p_{4}+608p_{6}.
\end{split}
$$
Here $A(x,y)=p(x+2y,x-4y)$ and $B(x,y)=p(x+2y,-x+4y)$ are the homogeneous enumerator polynomials; the first comes from the single-site version of $\sum_{D}D\otimes D^{\dagger}=3F$ and the second inserts one full swap. Detecting single-site errors forces $G_{1}=0$, and all remaining terms in each expression are nonnegative.

*Proof.* The identities are coefficient-by-coefficient expansions in the Weyl basis; a rational verification substitutes every $p_{j}$, $A_{w}$ and $G_{w}$ and checks equality. The implication $G_{w}=0$ for $w<d$ follows from the distance condition in Section 2. Detecting all single-site errors gives distance at least two and hence $G_{1}=0$; every other term in the three displayed expressions is nonnegative. $\square$

**A seven-site obstruction.** Consider the formal swap profile
$$
p=(26,20,39,3,6,0,1,1)/96 .
$$
It satisfies normalisation and the even/odd mass conditions. Substitution into the above transforms gives
$$
A=(1,5,21,11/2,200,33,628,200),\qquad
G=(0,0,0,315/2,126,1593,180,1224),
$$
so the coefficients of $p$, $A$ and $G$ are all nonnegative and $G_{1}=G_{2}=0$, yet $p(1,-3)=-23/3$. What is exhibited here is data satisfying the listed linear constraints. No three-level two-dimensional subspace producing it has been constructed, and the data must not be read as a code.

The obstruction survives demands of growing distance. Treat the profile as a formal inner code and use the substitution of Theorem 2. With $u=x+2y$ and $v=x-4y$ one has $(3h_{+}+h_{-})/4=A_{\mathrm{in}}$ and $(h_{+}-h_{-})/4=G_{\mathrm{in}}/3$, hence
$$
A_{\mathrm{new}}=A_{\mathrm{out}}\!\left(A_{\mathrm{in}},G_{\mathrm{in}}/3\right),\qquad
G_{\mathrm{new}}=G_{\mathrm{out}}\!\left(A_{\mathrm{in}},G_{\mathrm{in}}/3\right),
$$
where the second identity uses that $v\mapsto -v$ preserves $h_{+}$ and flips the sign of $h_{-}$. Both polynomials keep nonnegative coefficients, the lowest $y$-degree of $G_{\mathrm{new}}$ is at least $3d_{\mathrm{out}}$, and the negative endpoint sign is preserved by odd outer length and even stabilizer weights. Using long outer codes gives formal negative witnesses at lengths $7m$ whose formal distance ratio eventually exceeds $0.07$. Thus nonnegativity of $p$, $A$ and $G$, together with the substitution and low-weight vanishing, does not prove the high-distance target.

## 7. Three-copy necessary conditions

**Theorem 5.** If $p$ arises as the local-swap distribution of two copies of $\rho=P/2$ with $\operatorname{rank}P\le2$, then
$$
p_{7}\le 18\,(p_{3}+p_{5}+p_{6}). \tag{$*$}
$$

*Proof sketch.* Three copies of the same $\rho$ have zero weight on the totally antisymmetric subspace of the three copies, because $\operatorname{rank}\rho\le2$, and are invariant under a global swap of any two copies. At each site the permutation group $S_{3}$ decomposes into a trivial representation, a sign representation and a two-dimensional standard representation, with multiplicity spaces. Sectors containing a trivial representation contribute nothing to $p_{7}$. In the remaining sectors let $r$ be the number of sites carrying the standard representation; the other $7-r$ carry the sign representation. For a transposition, the all-negative vector lies in the fully symmetric power of the $r$ standard representations, and both the average over the three transpositions and the counting projection preserve this power; its orthogonal complement needs only nonnegativity of counting probabilities.

On the basis $X^{h}Y^{r-h}$ of homogeneous degree-$r$ polynomials, a transposition $S$ sends $Y\mapsto -Y$ and a three-cycle $T$ sends $(X,Y)\mapsto((-X-3Y)/2,(X-Y)/2)$; the inner-product matrix has $D_{hh}=3^{h}/\binom{r}{h}$. All-negative outcomes correspond to $h=0$ and the counts $3,5,6$ to $h=4,2,1$. Define
$$
H_{\mathcal I}=\sum_{U=I,T,T^{2}}U^{\top}D\,\mathrm{diag}(\mathbf 1_{h\in\mathcal I})\,U,\qquad
Q=(I+T+T^{2})\bigl(I-(-1)^{7-r}S\bigr),\qquad L=6I-Q .
$$
Here $Q/6$ is the global sign-representation projector. For $r=0,\ldots,7$ take $c_{r}=1,2,1,2,2,3,4,18$. Exact Schur elimination of
$$
L^{\top}\bigl(c_{r}H_{\{1,2,4\}}-H_{\{0\}}\bigr)L+Q^{\top}DQ
$$
gives strictly positive pivots throughout, with matrix order at most eight. Restricting to $\ker Q$ and using equality of the three transposition distributions gives $(*)$. $\square$

The profile $(4437,3199,4851,0,756,0,0,149)/13392$ passes the two-copy tests but has $p_{7}>0$ and $p_{3}=p_{5}=p_{6}=0$, so it cannot come from a real rank-two projector. The profile of Section 6 satisfies $(*)$; indeed its swap-count marginal admits a positive three-copy extension. Place $0,2,4$ local sign representations with weights $6,36,6$ and trivial representations elsewhere; separately place $0,2,6$ sign representations and one mixed standard representation with weights $40,6,2$, trivial elsewhere. The total weight is $96$ and positions are permuted at random. The first family fixes the counts and the second splits each pair of adjacent counts evenly, reproducing the stated $p$; the global trivial and standard masses are one half each and the sign mass vanishes. This extension matches only the swap data; the tensor-power structure of three copies of one $P/2$ remains to be proved.

An independent exclusion uses known two-positive endpoint states. Permute the seven sites at random and put $W(t)^{\otimes k}$ on $k$ sites, with $W(t)=I-t|\Omega\rangle\langle\Omega|$; the remaining sites carry product projectors, and the auxiliary vectors on each side may be entangled across them. Contracting a product vector cannot increase Schmidt rank, so the test must be nonnegative. Let $R_{s}$ be the probability of $s$ negative signs when local swaps are measured jointly on the two auxiliary vectors, with Bob's vector conjugated as needed. Averaging over $U\otimes U$ and site permutations and omitting a positive factor gives
$$
\sum_{j=0}^{7}\frac{p_{j}}{\binom{7}{j}}[z^{j}](1+rz)^{k}
\sum_{s=0}^{7-k}R_{s}(-2z)^{s}\ge 0,\qquad r=-\frac{1+t}{1-t}.
$$
The factor $2^{s}$ comes from the dimensions six and three of the local symmetric and antisymmetric spaces, and $(-1)^{s}$ from the full swap. With $k=3$, $t=1/2$ and two maximally entangled qutrit pairs prepared by each party on the remaining four sites one has $R=(4/9,0,4/9,0,1/9)$, and the left side for the denominator-$96$ profile is $-61/630$. This excludes that profile as a real rank-two projector, using the published three-copy endpoint result as an external input.

The profile $\tilde p=(37,28,48,1,9,2,2,1)/128$ satisfies the nonnegative enumerator conditions and $G_{1}=G_{2}=0$, with $\tilde p(1,-3)=-1$. Writing $s=7-k$ and $R(x,y)=\sum_{j}R_{j}x^{s-j}y^{j}$, positive partial transpose after local averaging requires $R_{j}\ge0$ and nonnegative coefficients of $R((2x+y)/3,(4x-y)/3)$, obtained from traces of the transposed normalised symmetric and antisymmetric projectors on the maximally entangled line and its complement. With $\sum_{j}R_{j}=1$, the lower bounds of the test expression for $k=0,\ldots,6$ are
$$
245/16384,\quad 2813/125440,\quad 257/11424,\quad 1/36,\quad 117/2240,\quad 0,\quad 1/2 .
$$
All are nonnegative, so none of these tests excludes $\tilde p$. The cases $k=4,5,6$ are imposed here as hypotheses; their endpoint values are open in general.

## 8. The local maximally mixed reduction

**Theorem 6.** The Werner state at $\alpha=-1/2$ is nondistillable at every finite copy number if and only if every rank-two code on $N$ qutrits satisfying the order-$t$ local maximally mixed condition with $t=\lfloor N/30\rfloor$ has $E_{N}(P/2)\ge0$. It suffices to check all sufficiently large $N$. The ratio $1/30$ is independent of the initial counterexample and its negative value; the total length needed for the conversion depends on both.

Here the local maximally mixed condition means that for every normalised logical state, and indeed every coherent superposition, and every set $S$ with $|S|\le t$, the reduced state on $S$ is exactly $I_{S}/3^{|S|}$. One direction is Step 2 of Theorem 1 with a counterexample on $b_{0}$ sites: the antisymmetric vector gives two embeddings with singlet overlap above $1/2$, the marked embedding with $b=2b_{0}+\ell$ has error $O(2^{-\ell})$, and a finite negative same-code projector exists. The other direction is immediate from $\operatorname{rank}P=2$.

*The mixing isometry.* Let $k=\lfloor4M/25\rfloor$, $L=3^{k}$, $N=M+b$ and $t=\lfloor N/30\rfloor$, with $k\ge2b$. Draw $C$ uniformly at random from $\mathbb F_{3}^{M\times k}$, let $h(z)$ be the first $2b$ coordinates of $z\in\mathbb F_{3}^{k}$, and let $D_{h(z)}$ be the tensor product of Weyl unitaries on the $b$ data sites. Choose $s\in\mathbb F_{3}$ and independent uniform cube roots of unity $\xi_{z,s}$, and define
$$
J=\frac{1}{\sqrt{3L}}\sum_{z,s}\xi_{z,s}\,|Cz+s\mathbf 1\rangle\otimes D_{h(z)} .
$$
Two properties hold with positive probability: any two labels have Hamming distance greater than $t$, and once $h(z)$ is fixed every label substring on at most $t$ coordinates is exactly uniform in the remaining free coordinates of $z$. With $V=\sum_{j=0}^{t}\binom{M}{j}2^{j}$ the probability satisfies
$$
\pi\ge 1-3^{k+1}V/3^{M}-(V-1)/3^{k-2b}.
$$
The first failure term is a union bound over nonzero message differences and constant offsets; a zero difference with different offset gives distance exactly $M$. The second comes from a nonzero row combination of weight at most $t$ vanishing on the last $k-2b$ columns. When both properties hold, $J^{\dagger}J=I$ and cross terms between distinct labels disappear upon tracing out all labels outside a chosen set. The observed label substring is independent of the Weyl key, and the uniform Weyl average maps every input operator $X$ to $\operatorname{Tr}(X)I/3^{b}$, so for $|S|\le t$
$$
\operatorname{Tr}_{S^{c}}(JXJ^{\dagger})=\operatorname{Tr}(X)\,I_{S}/3^{|S|}.
$$

*Sign preservation.* Put $H_{J}=(J\otimes J)^{\dagger}K_{N}(J\otimes J)$ and average over phases first. A product of four phases has nonzero mean only when the two labels form the same unordered multiset, leaving equal ordered pairs and swapped pairs. For two labels with physical words $a,b'$ the coefficient of an equal ordered pair is $2^{-\#\{i:a_{i}=b'_{i}\}}$ and that of a swapped pair has absolute value $2^{-M}$. Using the same $z$ with $s\ne s'$ gives six $L$ ordered pairs contributing exactly $2K_{b}/(3L)$ because $K_{b}$ is invariant under the simultaneous local unitaries; self-pairs contribute $2^{-M}$. For $z\ne z'$, averaging over $C$ gives $(5/6)^{M}$ per site, and conditioning raises the nonnegative coefficient to at most $(5/6)^{M}/\pi$. Data-block operators have norm at most $(3/2)^{b}$, whence
$$
\Bigl\|\tfrac{3L}{2}\,\mathbb E[H_{J}\mid C\text{ good}]-K_{b}\Bigr\|
\le (3/2)^{b}\Bigl[(1/2+3L/2)2^{-M}+\tfrac{3L}{2\pi}(5/6)^{M}\Bigr]. \tag{1}
$$
The constants $1/2$ and $3L/2$ bound self-pairs, all swapped pairs and different-$z$ diagonal pairs. The two inequalities
$$
h_{2}(1/30)+\ln(2)/30 < (4/25)\ln 3 < \ln(6/5)
$$
make $\pi\to1$ and the right side of (1) tend to zero. Since $E_{b}(\rho)=2^{b}\operatorname{Tr}[(\rho\otimes\rho)F_{b}K_{b}]$ and $J\otimes J$ commutes with the full swap at both ends, a strictly negative original trace yields, for every sufficiently large $M$, some good $C$ and definite phases preserving negativity. The quantifier is existential for the encoding, while the local maximally mixed condition then holds for all logical inputs of that encoding.

*Finite-length linear programs.* On two copies of a rank-two $\rho$ the exact enumeration constraints are $p_{j},A_{j},G_{j}\ge0$, $A_{0}=1$ and $G_{0}=0$; local maximally mixedness of order $t$ adds $A_{j}=G_{j}=0$ for $1\le j\le t$, because Weyl operators of such low weight compress to zero on the whole code. The exact optima of the resulting linear programs are

| $n$ | $t$ | minimum $E_{n}$ |
|---:|---:|---:|
| 7 | 1 | $1239/167$ |
| 8 | 1 | $12974/1419$ |
| 9 | 2 | $1297/429$ |
| 10 | 2 | $-101/7$ |

The first three rows give strict positivity for real code projectors under the displayed extra conditions; each row is certified by a dual certificate and attained by rational feasible data. For seven sites the certificate is the identity
$$
4509E_{7}=33453A_{0}-19710A_{1}+144A_{5}+57324G_{0}-17020G_{1}
+3356G_{2}+88G_{4}+1410048p_{6}.
$$
The negative ten-site value is attained by formal data only, and no real code is constructed. The values of $t$ are additional hypotheses, stronger than $\lfloor n/30\rfloor$ at these lengths; the table alone says nothing about the full endpoint.

*Why low-weight constraints are not enough.* For $S\subseteq[b]$ let $\Pi_{S}$ project onto exact antisymmetry on $S$ and symmetry elsewhere and set $T=\sum_{S}p_{|S|}\binom{b}{|S|}^{-1}\Pi_{S}/\operatorname{Tr}\Pi_{S}$. Define $a(X)=\operatorname{Tr}[T(X\otimes X^{\dagger})]$ and $g(X)=\operatorname{Tr}[T(2F_{b}-I)(X\otimes X^{\dagger})]$. Simultaneous Weyl conjugation makes both diagonal in the Weyl basis, and local Clifford conjugation and site permutation make the weight-$w$ coefficients equal to $A_{w}/(\binom{b}{w}8^{w})$ and $G_{w}/(\binom{b}{w}8^{w})$, so both forms are nonnegative for every complex matrix. Applying the formal $T$ of Section 6 in (1), with $\|TF_{b}\|_{1}=1$ and $2^{b}\operatorname{Tr}(TF_{b}K_{b})=-1$, yields a lifted $T'=(J\otimes J)T(J\otimes J)^{\dagger}$ with negative endpoint value. The lifted quadratic forms remain nonnegative, and every nonidentity low-weight Weyl operator satisfies $J^{\dagger}XJ=0$, so all required low-weight coefficients vanish exactly. Swap probabilities, normalisation and the full-swap mean are preserved; local unitary and site averaging can enforce permutation symmetry if desired. Taking $b=7$, $M=6000$, $k=960$ and $t=200$ gives $\pi>1-2\cdot10^{-12}$ and an error in (1) below $3\cdot10^{-16}<1/128$. Hence there is a formal negative example on $6007$ sites with the first $200$ orders vanishing. This is an existence estimate, not an enumeration of all labels. For a real projector the two-copy matrix has the rigid structure $(P/2)^{\otimes2}$, which these few quadratic forms do not enforce.

## 9. Scope and limitations

Theorems 1, 2 and 3 are conditional: they start from a finite-copy rank-two counterexample that has not been exhibited. Their constants are allowed to depend on the starting witness, and the conversion may increase the copy number; nothing here identifies a smallest length at which a counterexample must occur.

The outer-code amplification of Theorem 2 needs odd length and even stabilizer weights. It does not apply to arbitrary outer codes, and it proves only that some fixed logical rotation works, without specifying one. Theorems 4 and the seven-site data of Section 6 are statements about fixed lengths and about formal probability vectors respectively. The vector $(26,20,39,3,6,0,1,1)/96$ satisfies the written linear constraints, but no qutrit subspace realising it is known, and no claim of physical realisability is made.

Theorem 5 and the endpoint auxiliary tests are necessary conditions only. The three-copy inequality assumes the published endpoint result as an external input, and the cases $k=4,5,6$ of the auxiliary test are themselves open. The profile $\tilde p$ is not excluded by these tests. The linear program of Theorem 6 is an exact statement for the listed constraints at the listed lengths; the ten-site negative optimum is formal, and the stronger values of $t$ used there cannot be used to assert the endpoint. The $6007$-site example is a formal negative point in a linear relaxation, not a physical state and not a code.

The spectral route to the full problem is outside this manuscript. In that formulation one needs an unbounded-length estimate on the minimum eigenvalue of an averaged swap operator on symmetric subspaces; even a seven-site negative model would have to reach $E\le-1/2$ at $m\ge314665$ to force an actual rank-two witness, and the available negative models fall far short. The general endpoint, the existence of a physical counterexample, the Schmidt number of the explicit seven-site state, and priority of these reductions remain unresolved.

## 10. Reproducibility

The verification package for the distance reduction contains `werner_code_flag_check.py`, which checks the marked-embedding identity with complex embeddings and verifies the five-qubit recursion with rational arithmetic; `verify_code_swaps.py`, which checks exactly the four-, five- and six-site swap identities, the seven-site candidate data and the polynomial substitution for a five-qubit stabilizer outer code; `third_flags.py`, which uses rational Schur elimination for the seven-site three-copy inequality and confirms that no sector constant exceeds $18$; and `verify_ancilla_certificate.py`, which recomputes the negative ancilla test for the first candidate and the rational lower bounds for the second. Run `python run_all.py`. Trust level: exact integer and rational elimination; the published three-copy endpoint is an external SDP input and was not recomputed.

The package for the local maximally mixed reduction contains `verify_uniform_rate.py`, which checks the integer comparisons behind the ratio $1/30$, the probability and error bounds for the $6007$-site instance, the marked-phase averaging, and the spectrum and endpoint expectation of the seven-site candidate state; `verify_pure_bounds.py`, which checks the four rational linear-program certificates and the distributions attaining the relaxation optima; `verify_shortening.py`, which checks the enumerators after measuring and removing sites from two expansions; and `verify_ref_erasure.py`, which uses `ref_erasure.json` and `ref_pairs.json` to verify the three-copy permutation statistics of the seven-site candidate by direct substitution. Run `python run_all.py` under Python 3.10 or later with NumPy. Trust level: exact rational and integer checks for finite identities; the general proofs are analytic and are not verified by these scripts. The scripts deliberately do not test physical realisability of any formal profile.

## Cross-references

For the seven-site conditional encoding inequality and the exclusion of exact candidates, see `SevenSiteConditionalEncoding.md`. For the joint three-copy criterion, the spectral reduction and the remaining endpoint model, see `ThreeCopies.md`. For the lower bound on the seven-qutrit CSS subclass, see `CSSBound.md`. For the overall relation among these manuscripts, see `Overview.md`.

## References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Knill, E. and Laflamme, R., A theory of quantum error-correcting codes, Phys. Rev. A 55, 900 (1997). doi:10.1103/PhysRevA.55.900.
- Knill, E., Laflamme, R., and Viola, L., Theory of quantum error correction for general noise, Phys. Rev. Lett. 84, 2525 (2000). doi:10.1103/PhysRevLett.84.2525.
- Shor, P. W. and Laflamme, R., Quantum analog of the MacWilliams identities for classical coding theory, Phys. Rev. Lett. 78, 1600 (1996). doi:10.1103/PhysRevLett.78.1600.
- Laflamme, R., Miquel, C., Paz, J. P., and Zurek, W. H., Perfect quantum error correcting code, Phys. Rev. Lett. 77, 198 (1996). doi:10.1103/PhysRevLett.77.198.
- Calderbank, A. R., Rains, E. M., Shor, P. W., and Sloane, N. J. A., Quantum error correction via codes over GF(4), IEEE Trans. Inf. Theory 42, 1091 (1996). doi:10.1109/18.681315.
- Yu et al., Nat. Commun. 11, 2306 (2020), cited in the source notes for quantum marginal hierarchies. The DOI given there, doi:10.1038/s41467-020-20799-5, resolves to Yu, X.-D., Simnacher, T., Wyderka, N., Nguyen, H. C., and Gühne, O., "A complete hierarchy for the pure state marginal problem in quantum mechanics," Nat. Commun. 12, 1012 (2021). The discrepancy between the source citation and the DOI record is flagged here and has not been silently repaired.
- Huber, F. and Wyderka, N., Refuting spectral compatibility of quantum marginals, Quantum 9, 1918 (2025). doi:10.22331/q-2025-11-20-1918.
- Endpoint certificate and computational material for at most three copies, Zenodo 23992387 (2026), used as an external input in Section 7. doi:10.5281/zenodo.23992387.

The shared bibliography is `REFERENCES.bib`. Literature searches for an exact published version of the reductions in Sections 3, 5 and 8 remain unfinished and are explicitly not claimed as prior art.
