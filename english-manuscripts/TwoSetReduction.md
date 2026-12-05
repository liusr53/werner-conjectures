# Two-set equivalence for the finite-copy qutrit Werner endpoint and the Cauchy-Schwarz ratio Theta_N

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. The general Werner distillability conjecture is not proved, and no physical counterexample is constructed here.

## Abstract

For the three-level Werner state at the endpoint parameter $-1/2$, the finite-copy nondistillability assertion quantifies over all Schmidt-rank-two complex matrices and all finite copy numbers. We show that this assertion is equivalent to a statement about pairs of equal-size disjoint sets of ternary words; the reduction pays for the simplification with an increase in the number of copies. The equivalence is established in three steps: a complex-to-real reduction using an orthogonal marker, an exact encoding of signed even-integer amplitudes into sets whose parity decides the sign, and a final embedding that converts the two matrix factors into one rank-two orthogonal projector. We also isolate the sharp Cauchy-Schwarz ratio $\Theta_N$, prove that it is super-multiplicative, and show that a uniform subexponential bound $\Theta_N\le\exp(o(N))$ would force the exact constant $\Theta_N=1$ at every finite $N$. Two exhaustive searches over unions of Hamming layers are reported with their exact equality counts; neither finds a violation. The general conjecture remains open, the set inequality is unproved, and no physical counterexample is produced.

## 1. Introduction

Let $W=I-|\Omega\rangle\langle\Omega|/2$ on $(\mathbb C^3)^{\otimes2}$, with $|\Omega\rangle=|00\rangle+|11\rangle+|22\rangle$. The qutrit Werner endpoint asks whether
\[
Q_n(C)=\langle\operatorname{vec}C,W^{\otimes n}\operatorname{vec}C\rangle\ge0
\]
for every $n$ and every complex matrix $C$ of Schmidt rank at most two. A negative value at finite $n$ is a distillability witness; the conjecture that no such value exists is open. We write the whole discussion in terms of the rescaled operator
\[
G=2I-|\Omega\rangle\langle\Omega|=2W,
\]
so that a sign is unchanged and every factor of two is displayed.

This manuscript replaces the rank-two matrix by a pair of $0/1$ indicator vectors of equal-size disjoint word sets. The replacement is an equivalence across finite copy numbers, not a new inequality: a complex counterexample produces a set counterexample at a larger length, and a set inequality at every finite length implies the original assertion. The cost is measured in copies, which is why the asymptotic ratio $\Theta_N$ becomes the central object. We prove the structural consequences of that ratio but not the subexponential bound that would close the argument.

Relation to the rest of this collection. `PurityAndMoments.md` develops the equivalent purity and fidelity formulation, the four- and five-copy spectral bounds, and the Haar-moment criteria. `ThreeCopies.md` treats the three-copy joint spectral criterion. `GeneralCase.md` discusses solvable families and four-copy bounds. None of these manuscripts proves the general conjecture, and none supplies the missing bound on $\Theta_N$.

## 2. Setup and normalisation

For $n\ge1$ and $3^n\times3^n$ complex matrices $C,D$, define
\[
E_n(C)=\langle\operatorname{vec}C,G^{\otimes n}\operatorname{vec}C\rangle,\qquad
E_n(C,D)=\langle\operatorname{vec}C,G^{\otimes n}\operatorname{vec}D\rangle .
\]
The Schmidt rank of the bipartite vector $\operatorname{vec}C$ across Alice and Bob equals $\operatorname{rank}C$. For a nonempty word set $S\subseteq\{0,1,2\}^n$ put $s=\sum_{x\in S}|x\rangle$ and use the **unnormalised** rank-one matrix
\[
D_S=s\,s^{\top}.
\]
No $1/|S|$ appears in $D_S$; whenever a normalised projector is needed we write $D_S/|S|$ explicitly. We set
\[
A_n(S)=E_n(D_S),\qquad B_n(S,T)=E_n(D_S,D_T).
\]
Partial transposition on Bob gives $G^{\Gamma_B}=2I-F$, where $F$ is the swap. Since $\spec(F)=\{+1,-1\}$, we have $2I-F\succeq I$ and therefore
\[
A_n(S)\ge |S|^2>0
\]
for every nonempty $S$. This strict positivity is used whenever a ratio $\sqrt{A_n(S)A_n(T)}$ is formed. All words and all indices are ternary unless an explicit $\{0,1\}$ label is introduced for the parity marker.

## 3. The three equivalent statements

**Theorem 1.** The following three assertions are equivalent.

1. For every finite $n$ and every complex matrix $C$ with $\operatorname{rank}C\le2$, $E_n(C)\ge0$.
2. For every finite $N$ and every pair of disjoint nonempty sets $S,T\subseteq\{0,1,2\}^N$ of equal size, $E_N(D_S+D_T)\ge0$; equivalently the rank-two orthogonal projector $(D_S+D_T)/|S|$ has nonnegative energy.
3. For every finite $N$ and all nonempty sets $S,T\subseteq\{0,1,2\}^N$,
\[
|B_N(S,T)|^2\le A_N(S)A_N(T).
\]

*Proof that (1) implies (3).* Fix $S,T$ at length $N$. Every element of $\operatorname{span}\{D_S,D_T\}$ has rank at most two, so the $2\times2$ Gram matrix $\begin{pmatrix}A_N(S)&B_N(S,T)\\ B_N(S,T)&A_N(T)\end{pmatrix}$ is positive semidefinite by (1). Its second-order determinant is exactly (3). $\square$

*Proof that (3) implies (2).* Under (3), $A_N(S)+A_N(T)+2B_N(S,T)\ge(\sqrt{A_N(S)}-\sqrt{A_N(T)})^2\ge0$, and the left side is $E_N(D_S+D_T)$. When $|S|=|T|$ the matrix $(D_S+D_T)/|S|$ is an orthogonal projector of rank two. $\square$

The implication (2) $\Rightarrow$ (1) is the nontrivial direction. We prove its contrapositive in Sections 4 and 5: an arbitrary complex rank-two counterexample is converted into a pair of equal-size disjoint sets with negative $E_N(D_S+D_T)$ at a larger, still finite length.

## 4. From complex coefficients to real even-integer coefficients

Write $C=AB^\dagger$ with $A,B\in\mathbb C^{3^n\times2}$ and $E_n(C)<0$. Choose the orthogonal marker
\[
p=\frac{|0\rangle+i|1\rangle}{\sqrt2},\qquad q=\bar p,
\]
and write $p_m=p^{\otimes m}$, $q_m=q^{\otimes m}$. Define two real matrices
\[
X=p_m\otimes A+q_m\otimes\bar A,\qquad
Y=p_m\otimes\bar B+q_m\otimes B,
\]
and put $R=XY^{\top}$, which is real and has rank at most two. With $D=AB^{\top}$, direct block multiplication gives the identity
\[
E_{n+m}(R)=E_n\!\left(D+(-1)^m\bar D\right)+2^{m+1}E_n(C). \tag{4.1}
\]
To verify (4.1), note that one copy of $G$ acts on a coefficient matrix as $Z\mapsto2Z-\operatorname{tr}(Z)I$. In the marker basis $\{p,q\}$ the Gram matrix of the two diagonal matrix units is $\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$; the two off-diagonal units are mutually orthogonal, each of weight $2$, and have no cross term with the diagonal units. After $m$ tensor factors the diagonal part depends only on the parity of $m$, while the off-diagonal blocks are $C$ and $\bar C$, which have equal energy. Because the first term of (4.1) takes only the two finite values $E_n(D+\bar D)$ and $E_n(D-\bar D)$, some finite $m$ makes $E_{n+m}(R)<0$.

Negative energy is an open condition and the product $XY^{\top}$ keeps rank at most two under perturbations of the factors. We therefore approximate the entries of $X$ and $Y$ by rationals and then multiply the two factor matrices by a common positive integer so that all entries are even integers. From now on a real counterexample is written
\[
C=\sum_{j=1}^{2}a_j b_j^{\top}
\]
with even-integer coefficient vectors $a_j,b_j$.

## 5. Encoding signed integer amplitudes by parity

**Step 1: store an amplitude in a set.** Fix an even $h\ge\max_{x,j}(|a_j(x)|,|b_j(x)|)$ and an integer $k$ with $h\le2^{k-1}$. For every even integer $d$ that occurs, choose a subset $F_d\subseteq\{0,1\}^k$ containing $(h+d)/2$ even-parity words and $(h-d)/2$ odd-parity words. Then $|F_d|=h$ and
\[
\sum_{v\in F_d}(-1)^{|v|}=d .
\]
The order of the words inside $F_d$ is irrelevant. All logical labels are words over the letters $0,1$ of a qutrit physical system.

**Step 2: parity determines the sign of the expectation.** Let $s_L=|+\rangle^{\otimes L}$, $t_L=|-\rangle^{\otimes L}$ with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$, and let $e_0=(s_L+t_L)/\sqrt2$, $e_1=(s_L-t_L)/\sqrt2$ be the uniform even- and odd-parity vectors. For $v\in\{0,1\}^k$ set $e_v=\bigotimes_{i=1}^k e_{v_i}$. To encode $a_j(x)$, Alice adds the vector $\sum_{v\in F_{a_j(x)}}e_v$ to the original word $x$ and Bob is fixed to $s_L^{\otimes k}$ on that block of $kL$ positions; an independent block of $kL$ positions swaps the roles of the parties to encode $b_j(y)$.

When one side is fixed to $|+\rangle$, the effective single-site operator on the other side is $2I-|+\rangle\langle+|$. Hence on a marker of physical length $L$ the weights of $s_L$ and $t_L$ are $1$ and $2^L$, and their cross term vanishes. Introduce the integer Walsh coefficients and the contracted matrices
\[
f_d(u)=\sum_{v\in F_d}(-1)^{u\cdot v},\qquad
C_{u,w}=\sum_{j=1}^{2}\big(f_{a_j(x)}(u)\big)_x\big(f_{b_j(y)}(w)\big)_y^{\top}.
\]
Expanding both marker blocks, the encoded expectation is exactly
\[
2^{-2k}\sum_{u,w\in\{0,1\}^k}(2^L)^{|u|+|w|}\,E_n(C_{u,w}). \tag{5.1}
\]
The right side is a polynomial in $2^L$. Its top degree $2k$ receives only the term $u=w=(1,\ldots,1)$, whose coefficient is $2^{-2k}E_n(C)<0$. All remaining coefficients are independent of $L$, so some finite $L$ makes (5.1) negative. No interchange of a copy limit with a minimisation is used.

Every encoded column carries the same nonzero amplitude, a positive proportionality factor that may be divided out, leaving four $0/1$ indicator columns. Their sizes agree: each original word receives exactly $h$ logical tags, each logical tag contains $2^{k(L-1)}$ physical words, and the fixed side contributes $2^{kL}$ physical words in the additional block. This count is independent of whether the original amplitude is zero, positive, or negative.

**Step 3: one rank-two projector.** Add two positions on each side, tagging the first column by $00$ and the second by $11$. This makes the two Alice sets $X_1,X_2$ disjoint and likewise the two Bob sets $Y_1,Y_2$. Both the cross and the self matrix elements equal $(-1)^2=1$, so the negative energy is preserved. Write the four indicator columns as $x_1,x_2,y_1,y_2$ with common size $h'$, and set
\[
C'=\sum_{j=1}^2 x_j y_j^{\top},\qquad
D_X=\sum_{j=1}^2 x_j x_j^{\top},\qquad
D_Y=\sum_{j=1}^2 y_j y_j^{\top}.
\]
Finally add an even number $\ell$ of positions and put $z_j=|0^\ell\rangle x_j+|1^\ell\rangle y_j$, $Z=\sum_j z_j z_j^{\top}$. If $n'$ copies are present before this step, then
\[
E_{n'+\ell}(Z)=E_{n'}(D_X+D_Y)+2^{\ell+1}E_{n'}(C'). \tag{5.2}
\]
The two off-diagonal marker blocks have weight $2^\ell$ and matrices $C'$ and $C'^{\top}$, which have the same energy. Choosing $\ell$ large and even keeps (5.2) strictly negative. The vectors $z_1,z_2$ are indicators of two disjoint sets of size $2h'$, so $Z/(2h')$ is the rank-two orthogonal projector required in statement (2). This completes the contrapositive proof of (2) $\Rightarrow$ (1) and hence the proof of Theorem 1. $\square$

## 6. The Cauchy-Schwarz ratio and its super-multiplicativity

Define, for $N\ge1$,
\[
\Theta_N=\max_{\varnothing\ne S,T\subseteq\{0,1,2\}^N}
\frac{|B_N(S,T)|}{\sqrt{A_N(S)A_N(T)}} .
\]
Taking $S=T$ is allowed, so $\Theta_N\ge1$. Because the Cartesian product of word sets multiplies the numerator and both factors of the denominator, we obtain
\[
\Theta_{m+n}\ge\Theta_m\Theta_n ,
\]
and in particular $\Theta_{jm}\ge\Theta_m^{\,j}$ for every $j\ge1$. Consequently a single pair with $\Theta_m>1$ generates exponential growth along the subsequence $N=jm$.

**Proposition 2.** If there is a constant $C$ and a function $\varepsilon(N)\to0$ such that $\Theta_N\le\exp(\varepsilon(N)N)$ for every $N$, then $\Theta_N=1$ for every finite $N$, and statement (3) of Theorem 1 holds with the sharp constant.

*Proof.* If $\Theta_m>1$ for some $m$, then $\Theta_{jm}\ge\Theta_m^{j}=\exp(j\log\Theta_m)$, which is exponential in $N=jm$ and contradicts the assumed subexponential bound. Hence $\Theta_N\le1$ for all $N$, and $\Theta_N\ge1$ gives equality. $\square$

Conversely, a finite violating pair with $B_N(S,T)^2>A_N(S)A_N(T)$ yields an explicit negative witness
\[
C=D_S-\frac{B_N(S,T)}{A_N(T)}\,D_T,
\qquad
E_N(C)=A_N(S)-\frac{B_N(S,T)^2}{A_N(T)}<0,
\]
and $\operatorname{rank}C\le2$. Thus the whole endpoint question is equivalent to the single sharp inequality $\Theta_N=1$ at every finite $N$, but this manuscript does not prove that inequality.

## 7. Word counting and Boolean encoding obstructions

At a single ternary coordinate the kernel is
\[
g(a,b,c,d)=2\mathbf 1_{a=c,\,b=d}-\mathbf 1_{a=b,\,c=d},
\]
so that $B_N(S,T)=\sum_{x,y\in S;\,u,v\in T}\prod_i g(x_i,y_i,u_i,v_i)$. Equivalently, for disjoint $S,T$ one colours $S\cup T$ with two colours, picks $x,v\in S\cup T$, writes $D=\{i:x_i\ne v_i\}$, and for every $J\subseteq D$ forms the mixed words $y,u$ by swapping the letters in the positions of $J$. A term contributes $(-1)^{|D|-|J|}2^{|J|}$ when $x,y$ share a colour and $u,v$ share a colour, and vanishes if a mixed word leaves the set. The total is $E_N(D_S+D_T)$; the weights $-1$ and $2$ are the two allowed "keep/swap" pairings at a coordinate where the letters differ.

Three attempts fail for explicit reasons. First, the plain Gram route cannot work: on the one-copy singletons $\{0\},\{1\},\{2\}$ the matrix $B_1$ has diagonal $1$ and off-diagonal $-1$, so its quadratic form on the all-ones vector is $-3$, while every second-order principal minor is zero. One cannot represent all $B_N$ as positive inner products and invoke ordinary Cauchy-Schwarz. Second, taking absolute values before summing loses exponentially: for $S=\{0\}\times\{0,1\}^m$ and $T=\{1\}\times\{0,1\}^m$,
\[
A_N(S)=A_N(T)=4^m,\qquad B_N(S,T)=-4^m,
\]
but termwise absolute values of the four-word sum give $8^m$, a loss of $2^m$. The stronger guess $|B_N(S,T)|\le|S||T|$ also fails: with $U=\{00,11\}$, $S=0U$, $T=1U$ one gets $A_N(S)=A_N(T)=12$, $B_N(S,T)=-12$, while $|S||T|=4$. Third, summing all mixed words for a fixed pair of endpoints before taking absolute values still loses exponentially. Let $U\subset\{0,1\}^4$ consist of the words of weight $0,1,3,4$. The signed self-term at corners $0000,1111$ is $1+16-4\cdot2-4\cdot8=-23$; over all ordered endpoint pairs the signed sum is $580$ while the sum of absolute values after endpoint summation is $672$. For $S=0U^m$, $T=1U^m$ the ratio of the two methods is $(672/580)^m$, and cancellation between different endpoints remains uncontrolled.

## 8. Finite searches over unions of Hamming layers

For $N=4,\ldots,10$ we enumerated every set whose membership depends only on the number of nonzero coordinates, that is, every union of Hamming layers. Overlapping sets and sets of unequal size were allowed. The computation uses the local generating polynomial
\[
2(1+2ac)(1+2bd)-(1+2ab)(1+2cd),
\]
whose $N$-th power has coefficients equal to the signed totals of four-word weight patterns. In total $2{,}789{,}943$ distinct unordered pairs were tested, $26$ attained equality $B^2=A(S)A(T)$, and no violation occurred. On two copies a separate cross-check compared the physical four-word sum with the endpoint mixed-word formula on all $1{,}569$ unordered, disjoint, equal-size nonempty pairs.

Two caveats limit the evidential value of this search. The sets built around the common centre $0^N$ have an extra local two-dimensional support: every indicator lies in $\operatorname{span}(|0\rangle,(|1\rangle+|2\rangle)/\sqrt2)^{\otimes N}$, and the one-site compression of $G$ to Alice's plane is already positive semidefinite. Nonnegativity for all $2{,}789{,}943$ same-centre pairs therefore follows analytically at every length; the enumeration only tests the integer realisation. Evidence for the general conjecture should rest on the equivalences of Sections 4 and 5. As a correction, repeating the enumeration with distinct centres $0^n$ and $1^n$ for $4\le n\le10$ checked $2{,}794{,}000$ mask pairs and found $14$ equalities and no negatives. That search likewise establishes only the result for this particular family.

## 9. Scope and limitations

Statements (1), (2), and (3) of Theorem 1 are equivalent; the manuscript proves the equivalences but not any one of the three statements. Proposition 2 gives a sufficient asymptotic route, but no uniform subexponential bound on $\Theta_N$ is proved here and no pair with $\Theta_N>1$ has been found. The finite searches cover only Hamming-layer unions with the stated symmetry and do not test general rank-two encodings. The reduction does not depend on Tomar's finite-copy numerical certificate. The verification package additionally checks a signed symbolic case: a genuinely negative rank-three input has energy $-48$, and this value appears as the top coefficient of the encoded polynomial; this is a sign check of the identity (5.1), not a proof of the general reduction beyond the derived identities. A directed literature search did not confirm whether the precise statement "two equal-size indicator sets suffice across all finite copy numbers" already appears in print. This manuscript has not been peer reviewed, and priority for the statements and counts reported here is unconfirmed.

## 10. Reproducibility

The verification package `Werner-二集合归约验证包` accompanies the Chinese source. From its directory run, in order,
```sh
python verify_real_flags.py
python check_boolean_encoding.py
python boolean_werner.py
python boolean_obstructions.py
python werner_shell_search.py
```
Python 3.10+ is sufficient for the first four scripts; the last uses NumPy for the polynomial table but compares squares with arbitrary-precision integers.

- `verify_real_flags.py` checks the realification (4.1), the equal-size parity selection, the Walsh coefficients, and the marker signs against direct physical matrix elements. Trust level: exact rational and integer identities, no optimiser.
- `check_boolean_encoding.py` compares the physical four-word sum with the set-counting formula on the $1{,}569$ disjoint equal-size pairs at two copies. Trust level: exact integer enumeration.
- `boolean_werner.py` verifies the Fourier expansions of both parity encodings and the equal-size count. Trust level: exact arithmetic.
- `boolean_obstructions.py` checks the three-singleton Gram obstruction ($-3$ versus zero minors), the $2^m$ triangle-inequality loss ($4$ versus $8$ at one marker), the cardinality counterexample ($12,12,-12$ versus $4$), and the endpoint signed/absolute sums $580$ and $672$. Trust level: exact integer assertions.
- `werner_shell_search.py` builds the $N$-th power of the local polynomial for $N=1,\ldots,10$ and compares $B^2$ with $A(S)A(T)$ over all layer masks, printing per-length counts that total $2{,}789{,}943$ pairs and $26$ saturations. The script asserts $21^n<2^{63}$ for the contraction table; the final products and squares use Python big integers. Trust level: exact enumeration within the stated family.

No external SDP input is used anywhere in this manuscript.

## References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Pankowski, Ł., Piani, M., Horodecki, M., and Horodecki, P., A few steps more towards NPT bound entanglement, IEEE Trans. Inf. Theory 56, 4085--4100 (2010). doi:10.1109/TIT.2010.2050810.
- Wu, T. and Zou, Q., Sharp Plucker geometry for three-copy Werner distillation, arXiv:2608.02647 (2026). doi:10.48550/arXiv.2608.02647.
- Tomar, A., public endpoint certificate, Zenodo 23992387. Cited only to record that the reduction here does not use it; see `PurityAndMoments.md`.

The directed prior-art search for an exact published version of the two-set equivalence is unfinished; only the citations above were recovered. A complete bibliography is in `REFERENCES.bib`.
