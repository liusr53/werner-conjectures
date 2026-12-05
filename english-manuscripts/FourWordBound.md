# Sharp four-word support bound for the three-level Werner endpoint, the rank-three counterexample, and the five-word reduction

Author placeholder. Prepared 27 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. This manuscript treats restricted computational-basis supports and does not resolve the general Werner distillability conjecture.

## Abstract

For the three-level Werner state at $\alpha=-1/2$ we prove an exact inequality on a four-string support: when both parties are restricted to $S=\{0000,0111,1012,2220\}$, every coefficient matrix of rank at most two satisfies $Q_4\geq 3O/8$, where $O$ is the off-diagonal squared mass; the constant is attained and all rank-two zero vectors are classified. The equal-weight diagonal triple on three strings has Schmidt rank three and $Q_4=-1/16$, showing that the negative direction cannot enter the rank-two set. Using a two-copy theorem as an external input, we extend nonnegativity to all copy numbers when one side is supported on at most four strings. A parity reduction bounds the minimal five-word counterexample by six copies; enumeration gives 145 four-copy classes, of which 81 are certified and 64 were inconclusive, and the parity filter leaves 108 candidates. We document which statements already appear in the literature and label the priority search incomplete. The general endpoint conjecture remains open and no priority is claimed.

## 1. Introduction

Two parties hold three-level systems. Let $F$ be the swap and let $W=I-\tfrac12|\Omega\rangle\langle\Omega|$ with $|\Omega\rangle=\sum_{a=0}^2|aa\rangle$ unnormalised, obtained from the Werner state $\rho=(I-F/2)/(9-3/2)$ by partial transposition on Bob and removal of a positive factor. Writing $Q_n(\psi)=\langle\psi|W^{\otimes n}|\psi\rangle$, distillability from $n$ copies is equivalent to the existence of a vector of Schmidt rank at most two with $Q_n(\psi)<0$; see Dür et al., Phys. Rev. A 61, 062313 (2000), doi:10.1103/PhysRevA.61.062313.

This manuscript reports three connected results. First, on the specified four strings both sides, the sharp bound $Q_4\geq 3O/8$ is derived from the single-site matrix element and a nuclear-norm estimate; the derivation is self-contained and includes the equality case, the zero states and the rank-three value $-1/16$. Second, invoking a published two-copy endpoint theorem, nonnegativity is extended to arbitrary $n$ when Alice uses at most four strings and Bob is unrestricted. Third, a parity reduction and finite enumeration organise the five-word problem into 108 candidates and isolate the structural obstacle that prevents a naive extension of the four-word inequality.

The companion manuscript `FiveWordTheorem.md` completes the analysis by certifying 104 candidates and settling the last four with an exact determinant certificate, with minima exactly zero. The precedence audit below records that several ingredients already have published precursors. The general four-copy test-vector problem and the unrestricted Werner conjecture remain open.

## 2. Notation and normalisation

Throughout, $|\Omega\rangle$ is unnormalised, $W=I-|\Omega\rangle\langle\Omega|/2$, and the single-site matrix element is

$$
\langle ab|2W|cd\rangle=2\delta_{ac}\delta_{bd}-\delta_{ab}\delta_{cd}.
$$

A vector $\psi=\sum_{ij}C_{ij}|x_i\rangle_A|x_j\rangle_B$ is described by its coefficient matrix $C$; $\|\psi\|^2=\|C\|_F^2$ and the Schmidt rank is $\operatorname{rank}C$. For the four designated strings $x_1,\ldots,x_4$ in $S=\{0000,0111,1012,2220\}$ we set

$$
h_{ij}=h(x_i,x_j),\quad d_i=C_{ii},\quad D=\sum_i|d_i|^2,\quad O=\sum_{i\ne j}|C_{ij}|^2 .
$$

All formulas allow arbitrary complex coefficients and are homogeneous, so no normalisation is needed in the derivation. Distinct strings of $S$ differ in at least three positions. Computational-basis support means the number of possibly nonzero rows or columns of $C$, which is a condition different from the rank: a rank-two matrix can have all 81 columns nonzero.

## 3. The sharp inequality on four strings

### 3.1 Decoupling and the exact quadratic form

A nonzero matrix element $\langle x_i,x_j|W^{\otimes4}|x_k,x_l\rangle$ couples two ordered string pairs only if they agree at every mismatched position and in the two ordered letters there. In $S$, two distinct strings differ in at least three positions, so any pair coupled to $(x_i,x_j)$ with $i\ne j$ must have Alice string $x_i$ and Bob string $x_j$; these terms are independent of the rest. The fully matched pairs $(x_i,x_i)$ form a four-dimensional block. Substituting the single-site formula gives

$$
16Q_4=\sum_{i\ne j}2^{h_{ij}}|C_{ij}|^2+\sum_{ij}(-1)^{h_{ij}}\bar d_i d_j . \tag{1}
$$

### 3.2 The lower bound

Pairing the terms of the second sum and estimating real parts gives

$$
\sum_{ij}(-1)^{h_{ij}}\bar d_i d_j\geq 2D-\Big(\sum_i|d_i|\Big)^2 .
$$

A diagonal unitary aligns the phases of the $d_i$, after which the nuclear-norm bound and, for $\operatorname{rank}C\leq2$, the Cauchy--Schwarz inequality for at most two nonzero singular values give

$$
\sum_i|d_i|\leq\|C\|_*\leq\sqrt2\,\|C\|_F .
$$

Combining this with $\|C\|_F^2=D+O$ yields

$$
Q_4\geq\frac1{16}\sum_{i\ne j}(2^{h_{ij}}-2)|C_{ij}|^2\geq\frac38\,O, \tag{2}
$$

because $h_{ij}\geq3$ implies $2^{h_{ij}}-2\geq6$. Applying the same estimate to any $A\times A$ block of a larger support uses only the minimum distance of the chosen strings.

### 3.3 Sharpness, zero states and the rank-three direction

Take $C=(I_3-J_3/3)/\sqrt2$ on the first three strings and zero elsewhere, where $J_3$ is the all-ones matrix. This $C$ has rank two and Frobenius norm one; substitution into (1) gives $O=1/3$ and $Q_4=1/8$, so $Q_4/O=3/8$ and the constant is optimal.

If a nonzero rank-at-most-two $C$ attains $Q_4=0$, inequality (2) forces $O=0$. Then $C$ is diagonal with at most two nonzero entries, and (1) gives the necessary and sufficient condition: exactly two entries $d_i,d_j$ are nonzero and $d_j=-(-1)^{h_{ij}}d_i$. For instance $(|x_1,x_1\rangle+|x_2,x_2\rangle)/\sqrt2$ attains zero, since $h_{12}=3$.

The first three strings are pairwise at distance three. The normalized equal-weight triple $3^{-1/2}\sum_{i=1}^3|x_i,x_i\rangle$ has Schmidt rank three and gives $Q_4=-1/16$: the matched sum in (1) equals $(3-6)/3=-1$. This is the precise sense in which the negative direction cannot survive in the rank-two set.

The verifier regenerates the $16\times16$ compression directly from the single-site element and checks equation (1) for all ordered pairs, the value $-1/16$, all six rank-two diagonal zeros, the extremizer, and a five-word cancellation example. It also checks 1,840 eligible four-site column patterns among 2,380 multisets of relabelled columns, and 42 distinct-pair patterns on three to six sites with every Bob string included.

## 4. One-sided four-word nonnegativity at arbitrary $n$

Let $A\subset\{0,1,2\}^n$ with $|A|\leq4$, let the Alice support of $\psi$ lie in $\operatorname{span}\{|x\rangle:x\in A\}$, and let $\operatorname{rank}C\leq2$. We argue by strong induction on $n$. The case $n=1$ follows from $|\operatorname{tr}C|^2\leq2\|C\|_F^2$; the case $n=2$ is the published two-copy endpoint theorem. For $n\geq3$ the word set may be completed to four distinct strings, and restriction to a subspace preserves the result.

### 4.1 Two coordinate-deletion compressions

If one coordinate uses at most two letters, relabel them and let $P$ be its support. On the matched Bob subspace the compression is $I-|\Omega_r\rangle\langle\Omega_r|/2$ with $r\leq2$. For $r=2$ it is positive and its partial transpose is $I-F_2/2\geq0$, so the $2\times2$ PPT criterion gives separability; see Peres, Phys. Lett. A 77, 101 (1980), doi:10.1016/S0375-9601(96)00706-2. For $r=1$ the claim is direct, and on Bob's orthogonal complement the operator is a product identity with no coupling. The coordinate can be deleted.

If two coordinates give the same equality pattern among the four words, relabel letters and apply the same Bob-side permutation; Alice then occupies only states $|ii\rangle$ on those sites. When Bob's two letters differ the compression is positive diagonal and decoupled from the repeated-letter sector. When both sides repeat, write $|ii\rangle$ as the logical state $|i\rangle$; the single-site formula gives

$$
4W^{\otimes2}\big|_{\rm logical}=|\Omega\rangle\langle\Omega|+4P_{\ne},
\qquad P_{\ne}=\sum_{i\ne j}|ij\rangle\langle ij| .
$$

Averaging $|v\otimes\bar v\rangle\langle v\otimes\bar v|$ over independent cube-root phases for $v_i=e^{i\theta_i}$ gives $|\Omega\rangle\langle\Omega|+P_{\ne}$, and adding the separable operator $3P_{\ne}$ gives the required decomposition. Both coordinates can be deleted together.

### 4.2 The remaining column patterns

If neither deletion applies, every column uses all three letters, exactly one pair of rows coincides in each column, and any two columns have different repeated pairs. Since $n\geq3$, at least three distinct repeated pairs occur. Block the operator by the mismatch positions and ordered letters. A nonempty mismatch block contains at most two basis states: fixing a mismatch position fixes the Alice letter, at most two of the four rows carry it, and the Bob string is then determined. In $2^nW^{\otimes n}$ the diagonal entry is $2^h$ and a possible cross entry is $\pm2^h$, so both one- and two-dimensional blocks are positive semidefinite.

Moreover, for $x,y\in A$ with $x\ne y$ the block contains only $(x,y)$. A second state would require a third string $z\in A$ agreeing with $x$ wherever $x\ne y$ and with $y$ elsewhere, forcing every column's repeated pair to be either $\{x,z\}$ or $\{x,y\}$ and contradicting the existence of at least three pairs. Hence $A\times A$ decouples from all other basis states, those external expectations are nonnegative, and for $M$ the restriction of $C$ to $A\times A$,

$$
2^nQ_n(\psi)\geq\sum_{x\ne y\in A}(2^{h(x,y)}-2)|M_{xy}|^2\geq0 .
$$

This completes the induction. Since $W$ is invariant under $U\otimes\bar U$ at each site, local orthonormal bases may be chosen independently. A potential counterexample must therefore need at least five strings on each side in every product basis.

## 5. A five-word example and the limit of the method

Take $T=\{0000,1110,0001,1111,2222\}$ and set $u=|0000,1110\rangle$, $v=|0001,1111\rangle$. Every position of $T$ uses all three letters and $h(0000,1110)=h(0001,1111)=3$. The single-site formula gives

$$
\langle u|W^{\otimes4}|u\rangle=\langle v|W^{\otimes4}|v\rangle=\tfrac12,
\qquad
\langle u|W^{\otimes4}|v\rangle=-\tfrac12 .
$$

Thus $(u+v)/\sqrt2$ has rank two, off-diagonal weight one and expectation zero. It uses only the first four strings of $T$, and it shows exactly which cancellation obstructs a naive extension of inequality (2) to other supports.

A finite bound is available in the five-string class. If a negative example exists that needs exactly five strings on one side in every product basis, take one with minimal $n$. Each coordinate must split the five words into three nonempty groups, otherwise the first deletion applies; two coordinates cannot give the same three-group partition, otherwise the second deletion produces a smaller counterexample. There are $\left\{5\atop3\right\}=25$ such partitions, so in this class a negative example appears within at most 25 copies. This does not bound the general counterexample, whose support size is unrestricted.

## 6. The five-word reduction

### 6.1 The four-copy search

Restrict Alice to five strings and allow Bob all $3^4$ strings. A mismatch block $B$ has weight $w_B=2^h$, basis states $(x_i,y_i)$ with all $x_i$ distinct and all $y_i$ distinct, and matrix $w_BS_B$ with $(S_B)_{ij}=(-1)^{h(x_i,x_j)}$. If every triangle has positive sign product then $S_B=ss^\top$ for a sign vector $s$, and its contribution is nonnegative. If a negative triangle exists, the rank-at-most-two nuclear-norm argument applied to $M_{ij}=C_{x_iy_j}$ gives $Q_B\geq-2w_B\sum_{i\ne j}|C_{x_iy_j}|^2$, where $Q_B$ denotes the scaled contribution. The verifier accumulates the required compensation coefficient by coefficient and accepts a support only when one-dimensional blocks supply enough positive weight.

Columns using at most two letters are deleted by the three-copy result, and two columns with the same partition by the two-copy result. Four columns are then four distinct partitions among 25, giving $\binom{25}{4}=12{,}650$ unordered choices; quotienting by row permutations, site permutations and per-site letter relabellings and requiring five distinct rows leaves 145 classes. The singleton-block test certifies 81 classes and leaves 64 inconclusive. For example $A_1=\{0000,0111,0222,1012,2101\}$ passes: three negative-triangle blocks involve 32 coefficients, each covered by a singleton block. For $A_2=\{0000,0001,0110,1010,2222\}$, the matched-block estimate needs $2|C_{0000,0001}|^2$ of compensation, but that coefficient lies in a multidimensional block, so this test is inconclusive.

As a diagnostic only, 32 rank-two numerical searches were run on each of $A_1,A_2$, with 24 random and 8 rank-three-perturbed starting points, singular-value truncation to rank two, threshold $-10^{-10}$, and fixed seed 20261126 in `search_werner_five.py` (NumPy required). None of the 64 runs found a negative value; on $A_2$ the exact rank-two minimum is zero, the rank-three value is $-1/16$, and the numerical minimum was about $2.71\times10^{-14}$. These runs are not proofs.

### 6.2 Parity vectors and the 108 candidates

With word $0$ as reference, coordinate $\ell$ contributes the $\mathbb F_2$ vector $t_\ell$ with entries $t_{\ell,ij}=\mathbf 1\{x_{0\ell},x_{i\ell},x_{j\ell}\ \text{distinct}\}$. A set $K$ of coordinates is deletable exactly when $\sum_{\ell\in K}t_\ell=0$; hence a minimal counterexample has independent $t_\ell$ and

$$
n_{\min}\leq\binom{m-1}{2},
$$

which is six for $m=5$ and three for $m=4$. Enumerating five-row classes with distinct three-group partitions and filtering by independence and the singleton-block test gives the following table; an independent bit-mask implementation classifies all 1,081 independent representatives identically.

| copies | classes | linearly independent | certified | remaining |
|---:|---:|---:|---:|---:|
| 4 | 145 | 125 | 70 | 55 |
| 5 | 533 | 359 | 306 | 53 |
| 6 | 1,657 | 597 | 597 | 0 |

The 20 linearly dependent four-copy classes reduce to at most three copies; 11 were among the earlier 81 certified classes and nine are new, so four-copy coverage rises to 90 of 145. The remaining $55+53=108$ candidates are the input to `FiveWordTheorem.md`. For $A_2$ the four site masks are $32,16,48,4$; the first three XOR to zero, so those coordinates are deleted by the sign condition. The remaining single-site inequality then gives nonnegativity with Bob using all 81 strings, and the exact minimum of $A_2$ over normalized rank-at-most-two vectors is zero.

### 6.3 An independent argument beyond five words

If the Alice support contains a word $w$ that differs from every other word at every position, let $H$ be the binary string space generated by choosing the other two letters at each site. Alice may occupy all $H\cup\{w\}$, with $2^n+1$ words, and Bob remains unrestricted. For every $n\geq2$, $Q_n\geq0$.

Strings outside $H\cup\{w\}$ decouple: with Alice in $H$, a Bob letter equal to the $w$-letter at a site creates a fixed mismatch, and with Alice at $w$ the Bob string must match the whole Alice row at both endpoints. The outside contribution is nonnegative because each single-site compression to $H$ is positive semidefinite and the compression to the single row $w$ is positive diagonal. Ordering the remaining rows and columns by $H,w$, write

$$
M=\begin{pmatrix}B&u\\v^\dagger&d\end{pmatrix},\quad \operatorname{rank}M\leq2,
\qquad \mu=2^n,\quad T(B)=\|\sqrt A\,\mathrm{vec}(B)\|_2 ,
$$

where $A$ is the compression of $G^{\otimes n}$ to $H\times H$ and $0\leq A\leq\mu I$. The contribution of this core to $2^nQ_n$ is

$$
T(B)^2+|d|^2+2(-1)^n\operatorname{Re}(\bar d\,\operatorname{tr}B)
+\mu(\|u\|_2^2+\|v\|_2^2).
$$

For every rank-one $R$, $|\operatorname{tr}R|\leq T(R)$: the Bob partial transpose of $A-|\Omega_H\rangle\langle\Omega_H|$ equals $\bigotimes_j(2I-F_j)-\bigotimes_jF_j\geq0$, and $\mathrm{vec}(R)$ is a product vector. If $d=0$ the expression is immediately nonnegative. If $d\ne0$, the Schur complement gives $\operatorname{rank}(B-uv^\dagger/d)\leq1$ and hence

$$
|\operatorname{tr}B|\leq T(B)+(1+\sqrt\mu)\|u\|_2\|v\|_2/|d| .
$$

Substitution and $2ab\leq a^2+b^2$ give

$$
2^nQ_n\geq (T(B)-|d|)^2+\bigl(\mu-1-\sqrt\mu\bigr)
\bigl(\|u\|_2^2+\|v\|_2^2\bigr)\geq0 .
$$

For $n=4$ the coefficient is $11$. Taking $w=2222$ covers $A_2$ without the multi-copy literature theorem, but among the 1,081 independent representatives this condition excludes none of the 108 candidates.

## 7. Precedence audit

The following mapping was checked against the public literature. It does not establish priority for the unrestricted four-word one-sided statement.

| Statement | Audit finding |
|---|---|
| Mismatch-block decomposition with Hamming-parity signs | Already explicit in Yan, Lemma 9.3, pointing to Tomar, Section 4.2. |
| Both sides restricted to $\{0000,0111,1012,2220\}$ | Embeds in Yan, Proposition 9.8; the sharp constant $3/8$ and equality family are a specialisation of that framework. |
| Deleting a coordinate using at most two letters | Tomar, Lemma 6.1, is more general than this computational-basis case. |
| Support spanned by repeated strings $|j\rangle^{\otimes n}$, other side arbitrary | Covered by Yan, Theorem 9.18; papers bounding the number of nonzero entries allow a smaller support. |
| Arbitrary four-word one-sided support, the multi-coordinate separability criteria, and the finite five-word list | Not located as such in the searched literature; a candidate contribution, with priority unconfirmed. |

The search covered arXiv titles and abstracts, OpenAlex, Crossref and DataCite, followed by numbered theorems and references of the closest papers. Keyword combinations included Werner, distillability, partial trace, computational basis, sparse, Hamming, product strings, product vector, parity and copy removal. The main arXiv query returned 34 bibliographic records; a targeted abstract search covering 10--26 November 2026 found one further preprint. Database search and citation tracing can miss equivalent theorems stated in a different matrix language. The search is therefore incomplete, not conclusive.

An arXiv preprint submitted 25 November 2026 by Islam Faisal claims that the eight-dimensional Werner state $(23I-3F)/1448$ is undistillable at all copy numbers. That is $d=8$, $\alpha=-3/23$; its theorem does not yield the endpoint inequality at $d=3$, $\alpha=-1/2$. Only the claim and parameters were checked; its proof was not certified and it is not used here.

## 8. Scope and limitations

All statements here concern the specified subspaces and the critical parameter $\alpha=-1/2$. The general four-copy test-vector problem is open, and so is the unrestricted Werner distillability conjecture. The two-copy endpoint theorem and the three-copy result used in the deletion steps are external inputs whose proofs were not independently re-derived at every step. The four-string inequality and its equality family overlap existing special cases, and the audit above records that the constant $3/8$ is not claimed as new. No physical counterexample is constructed and formal moment models are not physical states. Priority has not been confirmed.

## 9. Reproducibility

The analytical verifier needs only the Python standard library. Run from the directory containing the source scripts:

```
python verify_werner.py
python verify_werner_parity.py
```

Expected output from `verify_werner.py`: `Four-word compression verified (16 x 16)`, `Rank-three diagonal triple gives Q = -1/16`, `All 6 rank-two diagonal zero examples give Q = 0`, `Rank-two extremizer gives Q = 1/8, O = 1/3, Q/O = 3/8`, `Five-word example gives diagonal entries 1/2, coupling -1/2, and Q = 0`, `Checked all 1840 eligible four-site patterns among 2380 column multisets`, `Checked all 42 distinct-pair patterns in the one-sided induction, including all Bob strings`, and `Five-word supports after reductions: 145 classes, 81 certified, 64 inconclusive`. Expected output from `verify_werner_parity.py` is the A2 mask line and the three table rows `4 145 125 70 55`, `5 533 359 306 53`, `6 1657 597 597 0`; the flag `--list` additionally prints all 108 representatives.

The numerical search `search_werner_five.py` requires NumPy and uses seed 20261126; it is a diagnostic and produces no certificate. SHA-256 hashes: `verify_werner.py` 3189e588518e833162b471e2e01c58f47f778882c836f75bc5efd3d1f9a72ce0, `verify_werner_parity.py` 63f0115f834e7a3506cac50263763245d3b036c5a75ffbdf27be4dafe4838881, `search_werner_five.py` 9fd78e1746f0337fbf2494258e597752f0e6bd3b1e2da418643a44c5dd79f2e2.

Trust levels: compression identities, the inequality (2) extremal data, the singleton-block classification and the parity table are exact integer or rational computations. The two-copy and three-copy endpoint results are external published certificates. The 64 rank-two optimisations are floating-point diagnostics with no probative value.

## References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Peres, A., Separability criterion for density matrices, Phys. Lett. A 77, 101--103 (1980). doi:10.1016/S0375-9601(96)00706-2.
- Harary, F., On the notion of balance of a signed graph, Michigan Math. J. 6, 143--146 (1959). doi:10.1307/mmj/1028989917.
- Tomar, A., Endpoint certificates and restricted supports, Zenodo 23992370 (2026), Sections 4.2 and 6.1. doi:10.5281/zenodo.23992370.
- Yan, C., Mismatch-block formulas and endpoint theorems, Zenodo 24114803 (2026), Lemma 9.3, Proposition 9.8, Theorem 9.18. doi:10.5281/zenodo.24114803.
- Endpoint certificate and computational material for at most three copies, Zenodo 23992387 (2026). doi:10.5281/zenodo.23992387.
- Lean verification of the three-copy endpoint, Zenodo 23895072 (2026). doi:10.5281/zenodo.23895072.
- Fu et al., Two-copy endpoint result, arXiv:2607.21367.
- Fraser et al., Two-copy endpoint result, arXiv:2607.24309.
- Faisal, I., arXiv:2611.34921v1 (2026). Different state and parameter; not used here.
- arXiv query: https://export.arxiv.org/api/query?search_query=%28ti%3Adistillability+OR+ti%3Aundistillability+OR+ti%3Anondistillability+OR+ti%3Adistillation+OR+ti%3A%22partial+trace%22%29+AND+%28ti%3AWerner+OR+abs%3A%22Werner+states%22%29&sortBy=submittedDate&sortOrder=descending&max_results=70
- OpenAlex query: https://api.openalex.org/works?search=Werner%20distillability%20computational%20basis

A complete bibliography is in `REFERENCES.bib`; references on diagonal-unitary invariance of separable matrices should be added before any external submission and are not yet collected.
