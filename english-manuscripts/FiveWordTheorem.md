# The one-sided five-word endpoint theorem for three-level Werner states at arbitrary copy number

Author placeholder. Prepared 28 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. The theorem is a restricted-support result. It does not prove the general Werner distillability conjecture, and no physical counterexample is constructed.

## Abstract

For the three-level Werner state at $\alpha=-1/2$, we prove that every vector of Schmidt rank at most two has nonnegative endpoint expectation at every finite copy number $n$, provided its support on Alice's side lies in the span of at most five strings of a sitewise product basis; Bob's support is unrestricted, and the roles of the parties may be exchanged. A sign-factorisation lemma permits entire coordinate sets to be deleted from a minimal counterexample, and a parity-vector argument bounds its length by six. An exact enumeration leaves 108 four- and five-copy supports. Local-filter certificates settle 104 of them. The last four are settled by a determinant certificate: the determinant of a $14\times14$ compression is a Hermitian form in degree-seven monomials in the ten Plücker coordinates of a $5\times2$ matrix, and its coefficient matrix is strictly diagonally dominant. Two independent enumeration paths agree on all 225,616 nonzero coefficients. The minimum in each case is exactly zero. The general conjecture, where both sides may require six or more strings, remains open.

## 1. Introduction

Let $F$ exchange two qutrits and let $|\Omega\rangle=\sum_{a=0}^2|aa\rangle$ be unnormalised. At $\alpha=-1/2$ the partial transpose of the Werner state is, up to a positive factor,
\[
G=2I-|\Omega\rangle\langle\Omega|,\qquad
H_n=G^{\otimes n},\qquad
Q_n(\psi)=2^{-n}\langle\psi|H_n|\psi\rangle .
\]
Writing a bipartite vector in the computational basis as $\psi=\sum_{x,y}C_{xy}|x\rangle|y\rangle$, its Schmidt rank equals $\operatorname{rank}C$. By the finite-copy distillability criterion of Dür, Cirac, Lewenstein and Bru{\ss}, the state is distillable from $n$ copies exactly when some $C$ of rank at most two has $Q_n<0$. The conjecture that this never happens is open.

We prove the endpoint statement for a restricted family defined by support, not by rank. Say that $\psi$ has *one-sided $m$-word support* if its Alice support lies in the span of $m$ computational strings, with Bob unconstrained. Since $H_n$ is invariant under $U\otimes\bar U$ at every site, the same statement holds for any product of local orthonormal bases. Our theorem covers $m\le5$; a negative example to the general conjecture would require at least six strings on each side in every such basis.

**Theorem 1.** For every $n\ge1$, every vector of Schmidt rank at most two with one-sided support on at most five strings satisfies $Q_n\ge0$. The same holds with Alice and Bob interchanged.

The proof has four stages. Section 3 gives a necessary and sufficient sign condition for deleting a set of coordinates from a minimal counterexample. Section 4 converts this into a parity vector and proves $n\le\binom{m-1}{2}$. Section 5 enumerates the minimal five-word representatives and reduces them to 108 supports, of which 104 are settled by local-filter certificates whose exact data format we describe. Section 6 proves the remaining four by a determinant certificate and exhibits zero-energy vectors, so the minima are exactly zero. Section 7 states the scope, Section 8 the reproduction data, and Section 9 the references.

Two companion manuscripts delimit the method. `FourWordBound.md` proves the sharp four-string inequality $Q_4\ge3O/8$, the rank-three value $-1/16$, and the finite five-word reduction, with a precedence audit. `CSSBound.md` proves a lower bound for seven-qutrit CSS codes. Our reduction uses the published endpoint theorem for at most three copies as an external input, and the preliminary interval of Section 5.5 uses a published four-copy interior result. Section 6 is derived from single-site matrix elements alone.

## 2. Notation and normalisation

For strings $x,y\in\{0,1,2\}^n$ let $h(x,y)$ be their Hamming distance. The unnormalised vector $|\Omega\rangle$ is fixed once and for all; changing it changes every factor of two. The single-site matrix element is
\[
\langle ab|G|cd\rangle=2\delta_{ac}\delta_{bd}-\delta_{ab}\delta_{cd},
\]
so a nonzero entry of $H_n$ requires the ordered letters to agree at both ends wherever a mismatch occurs. All expectations below use the unnormalised $H_n$; the factor $2^{-n}$ is restored only in $Q_n$.

For a nonempty coordinate set $K$, let $X$ be the set of distinct projections of the Alice words to $K$. Write $H_X$ for $G^{\otimes|K|}$ compressed to $\operatorname{span}X$ on Alice and left intact on Bob.

## 3. Deleting coordinates: the sign-factorisation lemma

**Lemma 2.** The following are equivalent.

1. $H_X$ is separable and positive across the Alice--Bob cut.
2. $H_X\succeq0$.
3. There are signs $s_x\in\{\pm1\}$ with $(-1)^{h_K(x,z)}=s_xs_z$ for all $x,z\in X$.

*Proof.* The implication (1)$\Rightarrow$(2) is immediate. For (2)$\Rightarrow$(3), restrict to the matched basis states $|x,x\rangle$. The principal submatrix has diagonal $1$ and off-diagonal entries $(-1)^{h_K(x,z)}$. If it is positive semidefinite it is a Gram matrix of unit vectors whose pairwise inner products have modulus one, so all vectors are collinear and the sign factorisation follows. This is the classical balance condition for signed graphs.

For (3)$\Rightarrow$(1), every nonzero matrix element $\langle x,y|H_X|z,w\rangle$ has sign $(-1)^{h_K(x,z)}$, as follows from the single-site formula by multiplication over $K$. Applying the Alice-side diagonal sign $|x\rangle\mapsto s_x|x\rangle$ turns $H_X$ into its entrywise modulus. At one site,
\[
|G|_{\rm entry}=|\Omega\rangle\langle\Omega|+2P_{\ne},
\qquad P_{\ne}=\sum_{a\ne b}|ab\rangle\langle ab|.
\]
To see that this is separable, let $v_a$ be independent uniform cube roots of unity and average $|v\otimes\bar v\rangle\langle v\otimes\bar v|$; the average is $|\Omega\rangle\langle\Omega|+P_{\ne}$, and adding $P_{\ne}$ gives the displayed operator. Entrywise modulus commutes with tensor products and computational-basis compression, and separability is preserved under local projections and sign changes. Hence $H_X$ is separable. $\square$

Now expand $H_X$ as a positive sum of rank-one product operators and contract each term with the test vector on $K$. Each remainder still has Schmidt rank at most two and its Alice support is the original support projected to the remaining coordinates. A negative total expectation forces at least one negative remainder. If every coordinate is removed, the expectation is $2\operatorname{Tr}\rho^2-1\ge0$ for a rank-two normalised $\rho$. This is the deletion lemma used below.

## 4. Parity vectors and the copy-number bound

Fix $m$ Alice words and take word $0$ as reference. Coordinate $\ell$ gives a vector $t_\ell\in\mathbb F_2^{\binom{m-1}{2}}$ with components
\[
t_{\ell,ij}=\mathbf 1\{x_{0\ell},x_{i\ell},x_{j\ell}\ \text{are three distinct letters}\},
\qquad 1\le i<j\le m-1 .
\]
At coordinate $\ell$, the product of the three anchored edge signs $(-1)^{h_K(x_0,x_i)}(-1)^{h_K(x_0,x_j)}(-1)^{h_K(x_i,x_j)}$ equals $+1$ when one or two distinct letters occur and $-1$ when all three are distinct. It is therefore $(-1)^{t_{\ell,ij}}$. Hence $\sum_{\ell\in K}t_\ell=0$ over $\mathbb F_2$ exactly when every anchored triangle has positive sign product, which by Lemma 2 permits deletion of $K$.

Take a negative example of minimal length in the at-most-$m$-words class. Its vectors $t_\ell$ must be linearly independent, for otherwise a nonempty subset sums to zero and could be deleted, contradicting minimality. Therefore
\[
n_{\min}\le\binom{m-1}{2}.
\]
For $m=4$ this gives at most three copies, recovering the one-sided four-word theorem from the published three-copy result. For $m=5$ it gives at most six copies, reducing the arbitrary-$n$ statement to lengths at most six.

## 5. Reduction to 108 finite supports

### 5.1 Enumerating minimal five-word representatives

Every column of a minimal representative uses all three letters, and the five rows must induce three distinct nonempty groups. There are $\left\{5\atop3\right\}=25$ such partitions. For each $n\in\{4,5,6\}$ the verifier chooses $n$ distinct partitions, quotients by row permutations, site permutations and per-site letter relabellings, and keeps representatives with five distinct rows. The triangle signature of a column is a six-bit mask, one bit for each pair $1\le i<j\le4$ of non-reference rows; a subset of sites can be deleted precisely when the corresponding masks XOR to zero. Each representative is tested for mask independence and then by the singleton-block bound below.

| copies | classes with distinct partitions | linearly independent | certified by singleton blocks | remaining |
|---:|---:|---:|---:|---:|
| 4 | 145 | 125 | 70 | 55 |
| 5 | 533 | 359 | 306 | 53 |
| 6 | 1,657 | 597 | 597 | 0 |

These four numbers per row are exact outputs of the enumeration. For four copies, 20 linearly dependent classes reduce to at most three copies; 11 of them were in the earlier 81-class list and 9 are new, so four-copy coverage rises from 81 to 90 of the 145 classes. An independent implementation using bit masks of Hamming-difference patterns classifies all $125+359+597=1{,}081$ linearly independent representatives identically. The remaining $55+53=108$ supports are the candidates treated next.

### 5.2 The singleton-block bound

The bound is a sufficient integer test. Partition the basis states by mismatch positions and ordered letters. A block $B$ has weight $w_B=2^h$ and basis states $(x_i,y_i)$ with all $x_i$ and all $y_i$ distinct, so its matrix in $2^nW^{\otimes n}$ is $w_BS_B$ with $(S_B)_{ij}=(-1)^{h(x_i,x_j)}$. A one-dimensional block contributes $w_B|C_{xy}|^2$. If every triangle has positive sign product then $S_B=ss^\top$ and the block is nonnegative. Otherwise, applying the nuclear-norm estimate to the rank-at-most-two submatrix $M_{ij}=C_{x_iy_j}$ gives a required compensation $-2w_B\sum_{i\ne j}|C_{x_iy_j}|^2$. If the one-dimensional blocks cover every such coefficient, $Q_n\ge0$ follows. Coefficients in multidimensional blocks have no available positive singleton term under this test.

### 5.3 Local-filter certificates for 104 supports

For 51 four-copy and all 53 five-copy candidates, the compressed endpoint operator admits a decomposition
\[
H_n\big|_X=R+\sum_t c_t\,\mathcal T\!\left[(A_t\otimes B_t)^\dagger H_{k_t}(A_t\otimes B_t)\right],
\qquad R\succeq0,\ c_t>0,\ 1\le k_t\le3 .
\]
Here $A_t,B_t$ are local linear maps sending prescribed strings to ternary strings of length $k_t$, with signs allowed and unspecified strings sent to zero, and $\mathcal T$ averages independent diagonal phases on Alice against conjugate phases on Bob, realised exactly by cube roots of unity. Local maps and phases preserve the Schmidt-rank bound, so the published three-copy endpoint theorem controls every bracket.

The certificate data are stored in `werner_104_certificates.json` in a fixed format. The top-level fields record the normalisation, the meaning of the restricted maps, the phase-average convention, the 104 cases and the 28 six-column restrictions. Each case has an identifier, the five Alice words, and a list of terms. Each term records an integer coefficient, a root list of fixed physical triples, an Alice map from original words to shortened words, a Bob map of the same type, and a sign for each Alice word. Unlisted words map to zero. The verifier regenerates the physical matrix from the single-site formula, subtracts each twirled pullback with its listed coefficient, and applies exact symmetric Schur elimination to every real symmetric residual block. Across 104 certificates it checks 326 local-filter terms, 79,890 residual blocks and 97,438 within-block entries, all in integer arithmetic. The candidate list is `五词剩余支撑.txt`.

### 5.4 Six-column restrictions and the four survivors

For each of the four unresolved identifiers $17,21,42,53$, the Bob strings are grouped into connected components by joining strings that occur together in a mismatch block. Projection onto a component is a Bob-side local operation and preserves rank at most two. Each support has exactly one component not already nonnegative or covered by the one-sided four-word result, and that component has exactly seven Bob strings. Deleting any one of them gives $28$ compressions of size $5\times6$: five are themselves positive semidefinite and the other $23$ admit one local map to at most three copies plus a positive semidefinite remainder. The restrictions are stored in the same JSON file with the omitted word recorded explicitly. A negative example would therefore have to use all seven columns of the single active component.

### 5.5 A preliminary interval, later superseded

For the four active components the rational comparison
\[
L(-1/2)-\tfrac{979}{1000}L(-4979/10000)+\tfrac{103}{25000}I\succeq0,
\qquad L(\alpha)=(I+\alpha|\Omega\rangle\langle\Omega|)^{\otimes4},
\]
together with the four-copy interior theorem gives $-0.00412\le\min Q_4\le0$ for each support. This interval is not used in the final proof; Section 6 replaces it by an exact result.

## 6. The determinant certificate for the last four cases

### 6.1 The input supports

Identifiers follow the 108-class catalogue, numbered from zero. We use
\[
Y=\{0000,0011,0102,1020,1122,2200,2211\},\qquad
Y'=\{0000,0011,1102,1200,1211,2122,2220\}.
\]

| ID | Alice's five strings | Bob component |
|---:|---|---|
| 17 | 0000, 0011, 0102, 1020, 2200 | $Y$ |
| 21 | 0000, 0011, 0102, 1020, 2211 | $Y$ |
| 42 | 0000, 0011, 0102, 1122, 2211 | $Y$ |
| 53 | 0000, 0011, 1102, 1211, 2122 | $Y'$ |

### 6.2 Compression to a $14\times14$ Hermitian matrix

Let $H$ be the $35\times35$ compression of $H_4$ to the $5\times7$ support, with basis ordered Bob first and Alice second. Every matrix element is a product of four single-site factors. Grouping rows by their nonzero support identifies the physical mismatch blocks, and exact symmetric rational elimination gives inertia $(28,6,1)$ for IDs 17, 21 and 42, and $(29,5,1)$ for ID 53. Each $H$ has exactly one negative eigenvalue.

For $U\in\mathbb C^{5\times2}$, vectors whose Alice columns lie in $\operatorname{ran}U$ have coefficient matrix $C=UV$ with arbitrary $V\in\mathbb C^{2\times7}$. Set
\[
K_U=(I_7\otimes U)^\dagger H(I_7\otimes U),
\]
a $14\times14$ Hermitian matrix. Since $H$ has one negative eigenvalue, $K_U$ has at most one; it is therefore enough to prove $\det K_U>0$ on a dense set.

### 6.3 Cauchy--Binet expansion and strict diagonal dominance

Define the ten Plücker coordinates $p_{ij}=U_{i1}U_{j2}-U_{i2}U_{j1}$ for $1\le i<j\le5$. Applying Cauchy--Binet twice, with $I_b,J_b$ the two Alice rows chosen in Bob column $b$, gives
\[
\det K_U
=\sum_{I,J}\overline{\prod_{b=1}^{7}p_{I_b}}\,
\det H[I,J]\,\prod_{b=1}^{7}p_{J_b}
= v(p)^\dagger B\,v(p).
\]
Here $I,J$ each have fourteen indices, $v(p)$ is indexed by degree-seven monomials, and each entry of the integer matrix $B$ is the sum of all minors yielding the same pair of monomials. Zero rows and columns are dropped. No algebraic relation among the Plücker coordinates is used.

The decisive check is strict diagonal dominance: for every row $\mu$ with a nonzero coefficient,
\[
d_\mu=B_{\mu\mu}-\sum_{\nu\ne\mu}|B_{\mu\nu}|>0 .
\]
Since $B$ is real symmetric, this makes $B$ positive definite on the listed monomials. All quantities are computed with unnormalised $H=G^{\otimes4}$.

| ID | inertia of $H$ | effective monomials | nonzero ordered coefficients | $\min_\mu d_\mu$ |
|---:|---|---:|---:|---:|
| 17 | (28, 6, 1) | 11,324 | 63,620 | 103,079,215,104 |
| 21 | (28, 6, 1) | 11,324 | 62,976 | 103,079,215,104 |
| 42 | (28, 6, 1) | 11,324 | 60,278 | 103,079,215,104 |
| 53 | (29, 5, 1) | 11,368 | 38,742 | 206,158,430,208 |

### 6.4 How the coefficient table is built and checked

The verifier reconstructs $H$ from the five Alice and seven Bob strings using the single-site formula. Rows of $H$ with one nonzero entry are treated as singletons; the remaining rows are grouped by support, which identifies a physical mismatch block. For each Bob column it enumerates all pairs of the five Alice rows on the left and on the right, retaining only pairings whose singleton intersections agree, and records a sign and a product of singleton entries. A base-eight encoding of the ten row pairs indexes the monomials, and a base-sixteen tag per block enforces equal left and right row counts inside each block. Nonzero minors are computed by fraction-free Bareiss elimination; the resulting polynomials are accumulated into the coefficient table, which is checked to be symmetric. Diagonal dominance margins are then computed by summing off-diagonal absolute values.

A second independently coded path expands minors by cofactors inside each physical block and fills the remaining rows from singletons, including permutation signs. The two paths agree item by item on all
\[
63{,}620+62{,}976+60{,}278+38{,}742=225{,}616
\]
nonzero coefficients and their positions. Both paths start from the same physical strings and the same single-site formula; they differ in the enumeration order and in the minor algorithm. Agreement is therefore a check on the coefficient construction, not on the mathematical reduction of Section 6.2.

The set of $U$ with all ten minors nonzero is dense; taking rows $(1,t_i)$ with distinct $t_i$ gives such a $U$. On this set $v(p)$ is nonzero, so $\det K_U>0$ and $K_U$ is positive definite. Closedness of the positive semidefinite cone gives $K_U\succeq0$ for all complex $U$, including degenerate two-dimensional planes, rank-one coefficient matrices and the zero vector.

### 6.5 Exact minima

In each of the four supports take $x,z$ to be the first two Alice strings; both lie in the Bob component and differ in exactly two positions. Then
\[
\psi=\frac{|x,x\rangle-|z,z\rangle}{\sqrt2}
\]
has Schmidt rank two and $Q_4(\psi)=0$, because the matched diagonal entries are equal and the two-position mismatch makes the cross term cancel. Combined with the lower bound of Section 6, the minimum of each full seven-column problem is exactly zero. All 108 candidates are excluded: a negative example, if one exists, requires at least six computational strings on each side in every local product basis.

## 7. Scope and limitations

The general Werner endpoint conjecture is not proved here. The result covers only vectors whose support is spanned by at most five computational strings on one side in a fixed product basis; by $U\otimes\bar U$ invariance it also covers the corresponding bases. No physical counterexample or physical state is constructed, and formal moment models are not physical states. The reduction uses the published three-copy endpoint theorem and a published four-copy interior result as external inputs; only Section 6 is derived from single-site matrix elements without them. The numerical rank-two searches reported in the source notes are diagnostics, not proof.

The four-string sharp bound $Q_4\ge3O/8$ for the specific two-sided support $\{0000,0111,1012,2220\}$ is an earlier result placed in the framework of Yan, and the single-coordinate deletion idea is covered by Tomar's more general lemma. The one-sided four-word statement, the multi-coordinate sign-factorisation criterion and the finite five-word list were not located in the searched literature, but the search described below is not exhaustive. Equivalent results stated in a different matrix language may have been missed. Priority for the specific bounds, certificates and classification is unconfirmed.

## 8. Reproducibility

All verifiers use only the Python standard library. From the directory containing `五词剩余支撑.txt` and `werner_104_certificates.json`, run:

```
python verify_werner_parity.py
python verify_werner_104.py
python verify_werner_final_four.py
python recheck_werner_coefficients.py
```

Expected output of `verify_werner_parity.py` starts with an explicit check of the earlier example $A_2$, then prints the table of Section 5.1 with rows `4 145 125 70 55`, `5 533 359 306 53` and `6 1657 597 597 0`. `verify_werner_104.py` reports `Certified 51 four-copy and 53 five-copy supports`, `Checked 326 local-filter terms, 79890 residual blocks, 97438 within-block entries`, and 28 passing six-column deletions. `verify_werner_final_four.py` prints four records with coefficient counts 63,620 / 62,976 / 60,278 / 38,742, monomial counts 11,324 / 11,324 / 11,324 / 11,368, minimum margins 103,079,215,104 in the first three cases and 206,158,430,208 in the last, with negative index one and sample determinants 212370208432133096079360, 837243897625020274311168, 1942292911258530754854912 and 4739621549411266352644096. `recheck_werner_coefficients.py` reports a coefficient-by-coefficient match for all 225,616 entries.

| Check | Trust level |
|---|---|
| Parity enumeration, residual-block tests, inertia counts | Exact integer or rational computation |
| Coefficient tables and diagonal dominance | Exact integer computation, two independent paths |
| Three-copy endpoint and four-copy interior theorem | External published certificates |
| Dense-set determinant evaluation | Exact integer consistency check of Cauchy--Binet |

SHA-256 digests of the scripts and data files are listed in `REPRODUCE.md`. No floating-point optimiser is used in any proof step.

## 9. References

- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Harary, F., On the notion of balance of a signed graph, Michigan Math. J. 6, 143--146 (1959). doi:10.1307/mmj/1028989917.
- Tomar, A., Endpoint certificates and restricted supports, Zenodo 23992370 (2026), Section 4.2. doi:10.5281/zenodo.23992370.
- Yan, C., Mismatch-block formulas and endpoint theorems, Zenodo 24114803 (2026), Lemma 9.3, Proposition 9.8, Theorem 9.18. doi:10.5281/zenodo.24114803.
- Endpoint certificate and computational material for at most three copies, Zenodo 23992387 (2026). doi:10.5281/zenodo.23992387.
- Lean verification of the three-copy endpoint, Zenodo 23895072 (2026). doi:10.5281/zenodo.23895072.
- Fu et al., Two-copy endpoint result, arXiv:2607.21367.
- Fraser et al., Two-copy endpoint result, arXiv:2607.24309.
- Faisal, I., On the eight-dimensional Werner state, arXiv:2611.34921v1 (2026). A different state and parameter; not used in this proof.

The literature and priority search covered arXiv title and abstract queries, OpenAlex, Crossref and DataCite, with keyword combinations including Werner, distillability, partial trace, computational basis, sparse, Hamming, product strings, parity and copy removal. The main arXiv query returned 34 records and a targeted abstract search of 10--26 November 2026 returned one further preprint. It was not exhaustive, and no claim of novelty is made. A complete bibliography is in `REFERENCES.bib`. Cross-references: `FourWordBound.md`, `CSSBound.md`, `Overview.md`.
