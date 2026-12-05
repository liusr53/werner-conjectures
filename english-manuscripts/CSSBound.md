# Exact energy minima for two-dimensional subspaces of ternary seven-qutrit CSS codes

Author placeholder. Prepared 28 November 2026.

Status: unreviewed research manuscript. Priority is not claimed. Theorem 1 is a self-contained statement about a restricted code class. The diagnostic sections that follow it are necessary tests of a formal moment model and do not prove the Werner conjecture or construct a physical counterexample.

## Abstract

We determine the exact minimum of the local-swap energy $E_7$ over all two-dimensional subspaces of a seven-qutrit CSS code of distance at least three encoding one logical qutrit. The minimum is thirteen and is attained by an explicit code. The proof replaces the continuous optimisation over logical planes by a Weyl-weight formula, reduces the problem to four logical Weyl lines, and finishes with an exact enumeration of systematic generator matrices modulo row operations and coordinate permutations. We give the extremal generator matrix and its four weights so that the bound can be checked by hand. A separate section records necessary spectral and moment constraints for a formal candidate with energy minus one quarter. These constraints are diagnostics of a finite model, not existence statements. The general seven-site problem and the realisability of the candidate remain open.

## 1. Introduction

The three-level Werner state at $\alpha=-1/2$ is the positive operator $\rho_\alpha=(I-\tfrac12 F)/6$, where $F$ exchanges the two qutrits. Its partial transpose on the second subsystem is proportional to
\[
W=I-\tfrac12|\Omega\rangle\langle\Omega|,\qquad |\Omega\rangle=\sum_{a=0}^2|aa\rangle .
\]
A rank-two matrix $C$ gives a bipartite vector $\psi=\operatorname{vec}C$ of Schmidt rank at most two. Distillation from $n$ copies is equivalent to the existence of $C$ with
\[
Q_n(C)=\langle\operatorname{vec}C,W^{\otimes n}\operatorname{vec}C\rangle<0,
\]
a criterion established by Dür, Cirac, Lewenstein and Bru{\ss}. The conjecture that no such $C$ exists is open; see `Overview.md` for the relation among the results in this collection.

This manuscript proves an exact statement for a physically motivated subclass of rank-two vectors: two-dimensional subspaces of a stabilizer code. We consider ternary CSS codes of length seven, distance at least three, encoding one logical qutrit, and we write $P\subset\mathcal C$ for an arbitrary two-dimensional logical subspace. The relevant quantity is
\[
E_7(P/2)=\operatorname{Tr}\!\left[(P/2)^{\otimes2}\bigotimes_{i=1}^7(2F_i-I)\right],
\]
where $F_i$ swaps the $i$-th qutrit of the two copies. Our main result is the following.

**Theorem 1.** Let $\mathcal C$ be a seven-position ternary CSS code of distance at least three, encoding one logical qutrit. Then every two-dimensional subspace $P\subset\mathcal C$ satisfies $E_7(P/2)\ge13$, and equality occurs for the code displayed in Section 5.

Theorem 1 covers an entire code class, is independent of any external finite-copy endpoint certificate, and is proved from single-site matrix elements plus exact integer enumeration. Its proof is self-contained. Sections 6 to 8 are a separate contribution: they test a formal seven-site moment model with energy $-\tfrac14$ against progressively stronger necessary conditions. We keep that material clearly separated because passing those tests does not construct a state or a code, and because the model itself has not been shown to come from a real encoding. The two companion manuscripts `SevenSiteConditionalEncoding.md` and `ThreeCopies.md` establish a conditional-encoding inequality and a three-copy joint criterion for all two-erasure codes; neither is used in Theorem 1.

The rest of the paper is organised as follows. Section 2 fixes conventions. Section 3 derives the Weyl-weight formula. Section 4 reduces the optimisation to four integers. Section 5 gives the enumeration and the extremal code. Sections 6 to 8 report the diagnostics. Section 9 states the scope, Section 10 the reproduction data, and Section 11 the references.

## 2. Conventions and code definition

Let $X$ and $Z$ be the ternary shift and clock operators on $\mathbb C^3$, acting as $X|a\rangle=|a+1\rangle$ and $Z|a\rangle=\omega^a|a\rangle$ with $\omega=e^{2\pi i/3}$. For $x,z\in\mathbb F_3^7$ put $D_{x,z}=X^{x}Z^{z}$; these are the Weyl operators. Their weight $w(x,z)$ is the number of positions where $(x_j,z_j)\ne(0,0)$. The swap identity
\[
3F=\sum_{x,z\in\mathbb F_3^7} D_{x,z}\otimes D_{x,z}^\dagger
\]
holds in local dimension three.

A ternary CSS code is specified by an $X$-stabilizer space $A\subseteq\mathbb F_3^7$ and a $Z$-stabilizer space $B\subseteq\mathbb F_3^7$ with $A\perp B$ under the standard inner product; the logical space has dimension $7-\dim A-\dim B$. We take $\dim A+\dim B=6$. Let the columns $c_j$ of a generator matrix for $W=A+\langle\ell_X\rangle$ be indexed by physical position. The syndromes of errors of weight one are the nonzero ternary multiples of the $c_j$, and those of weight two are sums of two such multiples. The code corrects any two erasures exactly when these syndromes fail to exhaust the syndrome space, so that some vector of $\mathbb F_3^k$ lies outside their union and can serve as the logical label. This is the test implemented in Section 5. The distance condition is imposed on the three-dimensional mother code that contains the chosen logical plane.

Two conventions matter for every sign and factor below. First, $|\Omega\rangle$ is unnormalised, so $F^{\Gamma_B}=|\Omega\rangle\langle\Omega|$ exactly. Second, the energy is computed with $2W=2I-|\Omega\rangle\langle\Omega|$ in the operator and $P/2$ as the density, giving $\|\operatorname{vec}(P/2)\|^2=1/2$. Local unitaries at the physical sites leave the set of attainable energies invariant, so only the stabiliser data enter.

## 3. The Weyl-weight formula

**Lemma 2.** For any state $\rho$ supported in a CSS code $\mathcal C$,
\[
E_7(\rho)=3^{-7}\sum_{x,z\in\mathbb F_3^7}(-1)^{7-w(x,z)}2^{w(x,z)}
\,|\operatorname{Tr}(\rho D_{x,z})|^2. \tag{1}
\]

*Proof.* The nine single-site Weyl operators satisfy $\operatorname{Tr}(D^\dagger D')=3\delta_{DD'}$ and form an orthogonal basis of operators on $\mathbb C^3$. Hence
\[
\sum_{x,z\in\mathbb F_3}|\operatorname{Tr}(\rho D_{x,z})|^2=3\operatorname{Tr}\rho^2,
\]
and the term $(x,z)=(0,0)$ contributes $|\operatorname{Tr}\rho|^2=1$. Since $\operatorname{Tr}[\rho^{\otimes2}F]=\operatorname{Tr}\rho^2$ and $\operatorname{Tr}[\rho^{\otimes2}I]=1$,
\[
\operatorname{Tr}[\rho^{\otimes2}(2F-I)]
=2\operatorname{Tr}\rho^2-1
=\tfrac13\sum_{x,z}c_{x,z}|\operatorname{Tr}(\rho D_{x,z})|^2,
\qquad c_{0,0}=-1,\quad c_{x,z}=2\ ((x,z)\ne(0,0)).
\]
For seven sites, expanding $\bigotimes_i(2F_i-I)$ in this single-site basis produces only terms $D\otimes D^\dagger$ with the same Weyl label on the two copies. Their expectation factorises as $\prod_i|\operatorname{Tr}(\rho D_i)|^2$, and the coefficients multiply. A label with $w$ nonidentity sites therefore carries $\prod c_i=(-1)^{7-w}2^w$, divided by $3^7$. This is (1). $\square$

**Lemma 3.** Let $h_\ell$ be the sum of the coefficients $(-1)^{7-w}2^w$ over all Weyl operators in the coset of the stabiliser normaliser with logical Weyl label $\ell$. Then
\[
E_7(\rho)=3^{-7}\sum_{\ell\in\mathbb F_3^2}h_\ell
\,|\operatorname{Tr}(\rho_L D_\ell)|^2,
\]
where $\rho_L$ is the reduction of $\rho$ to the logical qutrit and $D_\ell$ is any representative of the coset.

*Proof.* Outside the normaliser, $\operatorname{Tr}(\rho D_{x,z})=0$ because the corresponding stabilizer anticommutes with $D_{x,z}$ and $\rho$ is supported in the code. Inside the normaliser, two representatives of the same coset differ by a stabilizer, which acts as the identity on the code, so their expectations coincide. Grouping the terms of (1) by coset gives the expression with $h_\ell$. $\square$

## 4. Reduction to four integers

The logical space is three dimensional. A rank-two projector on it can be written
\[
P=I-|v\rangle\langle v|
\]
for a unit vector $|v\rangle$. The eight nonzero logical Weyl labels form four conjugate pairs, called lines; the two labels on a line have the same weight $h_L$, and the label $\ell=(0,0)$ carries $h_0$. Since $\operatorname{Tr}D_\ell=0$ for $\ell\ne0$,
\[
\operatorname{Tr}(\rho_L D_\ell)=-\tfrac12\langle v|D_\ell|v\rangle,
\qquad
|\operatorname{Tr}(\rho_L D_\ell)|^2=\tfrac14|\langle v|D_\ell|v\rangle|^2 .
\]
The Weyl orthogonality relation gives $\sum_\ell|\langle v|D_\ell|v\rangle|^2=3$; subtracting the identity term leaves $2$, and conjugate labels have equal expectations. Hence, with one representative per line,
\[
\sum_{L=1}^{4}|\langle v|D_L|v\rangle|^2=1.
\]
Each line contributes $\tfrac12 h_L|\langle v|D_L|v\rangle|^2$, because its two conjugate labels have the same weight and the same expectation. Therefore
\[
E_7(P/2)=3^{-7}\Bigl(h_0+\tfrac12\sum_{L=1}^4 h_L
|\langle v|D_L|v\rangle|^2\Bigr)
\ge 3^{-7}\Bigl(h_0+\tfrac12\min_L h_L\Bigr). \tag{2}
\]
Equality is obtained by choosing $|v\rangle$ to be an eigenstate of the Weyl operator on the line of minimum weight. The continuous optimisation is thus eliminated:
\[
\min_{P\subset\mathcal C}E_7(P/2)=3^{-7}\Bigl(h_0+\tfrac12\min_L h_L\Bigr). \tag{3}
\]
Formula (3) applies to any single-logical-qutrit stabilizer code of any length; the seven-site case is a finite instance of it.

## 5. Enumeration and the extremal code

Interchanging the $X$ and $Z$ stabiliser types preserves the multiset of Weyl weights. Hence it suffices to consider systematic forms $W=[I_k\mid C]$ with $k\le4$, where the $X$-stabiliser generator rows are the identity on the first $k$ positions and $C$ is a $k\times(7-k)$ ternary matrix. Each column of $C$ is taken from the projective representatives of $\mathbb F_3^k$ whose first nonzero entry is one, together with the zero column. For $k=1,2,3,4$ there are $(3^k+1)/2=2,5,14,41$ such columns, and the numbers of multisets of $7-k$ columns are
\[
\binom{7}{6}=7,\quad \binom{9}{5}=126,\quad
\binom{17}{4}=2380,\quad \binom{43}{3}=12341,
\]
which sum to $14{,}854$. This is the sense in which $14{,}854$ column-multiset representatives are screened.

For each representative the distance condition is tested by computing the syndromes of all weight-one and weight-two errors and requiring a logical operator outside their span. Records passing this test are then reduced by coordinate permutations and single-site sign symmetries. At $k=4$ the enumeration retains $8{,}304$ parameter records; a single code may admit more than one representation. For each record we evaluate $2h_0+\min_L h_L$ by summing $(-1)^{7-w}2^w$ over the stabiliser masks. The minimum over all records is
\[
2h_0+\min_L h_L=56862=26\cdot3^7.
\]
Substitution into (3) gives $\min E_7\ge13$.

**The extremal code.** The following systematic generator matrix attains the bound. Its $X$-stabiliser generators are
\[
G_X=\begin{pmatrix}
1&0&0&0&0&1&1\\
0&1&0&0&0&1&2\\
0&0&1&0&1&0&1\\
0&0&0&1&1&0&2
\end{pmatrix},
\]
and a basis of the $Z$-stabiliser space is
\[
G_Z=\begin{pmatrix}
0&0&2&2&1&0&0\\
2&2&0&0&0&1&0\\
2&1&2&1&0&0&1
\end{pmatrix}.
\]
The dual vector that fixes the logical $X$ axis has first four coordinates $(1,2,2,1)$. Summing the weights over the four logical lines gives
\[
h_0=16767,\qquad h_{L_1}=h_{L_2}=h_{L_3}=h_{L_4}=23328 .
\]
Hence $2h_0+\min_Lh_L=2\cdot16767+23328=56862$ and (3) gives $E_7=56862/(2\cdot3^7)=13$. Because all four lines have equal weight, every two-dimensional logical plane of this mother code has energy exactly thirteen, not only the minimising eigenstate. This proves sharpness and completes the proof of Theorem 1. $\square$

The enumeration is exact integer arithmetic. It uses no optimiser and no published finite-copy endpoint certificate. The verifier reconstructs the generator matrix, checks the distance condition, forms the stabiliser masks, sums the Weyl weights, and asserts the recorded minimum. The explicit matrices above let a referee reproduce the extremal value by hand.

## 6. A formal negative candidate and its one-site spectra

The remaining sections concern a different object: a formal seven-site moment model with $E_7=-\tfrac14$. It specifies 153 three-copy permutation moments, and no encoding producing them is known. We record necessary constraints that any real negative-witness code must satisfy and that this model happens to pass. They are diagnostics, not part of Theorem 1.

For a rank-two code state $\rho=P/2$ let $\tau_i$ be its $i$-th one-site reduction and set
\[
A_1=3\sum_{i=1}^7\operatorname{Tr}\tau_i^2-7,\qquad
D=\tfrac17\sum_{i=1}^7\det\tau_i .
\]
For a trace-one three-dimensional state, $6\det\tau=1-3\operatorname{Tr}\tau^2+2\operatorname{Tr}\tau^3$, so both quantities are linear in the three-copy permutation moments. Replacing the linear functionals in the real-code three-copy Choi constraints gives three rational certificates:
\[
\begin{aligned}
A_1+\tfrac{458196}{962585}E_7&>2.49998,\\
-A_1+\tfrac{242}{270891}E_7&>-6.50008,\\
-D+\tfrac{6498}{982147}E_7&>-0.012879.
\end{aligned} \tag{4}
\]
Thus $E_7<0$ forces $2.49998<A_1<6.50008$ and $D<0.012879$. The thresholds are conservative roundings of the exact bounds
\[
\begin{aligned}
\min A_1&\ge\tfrac{16559446780430926092053776584306506920543}
{6623816908800000000000000000000000000000},\\
\max A_1&\le-\tfrac{3365735251251515320138823222849549310277}
{517799116800000000000000000000000000000},\\
\max D&\le-\tfrac{108799940247611478678611089266301129451}
{8448035635200000000000000000000000000000},
\end{aligned}
\]
with the $E_7$ coefficients as displayed in (4). The candidate has $A_1=4.033512524804$ and $D=0.00422586667$, so it passes all three tests.

The bounds are close to values attained by real zero-energy codes, which is why they are informative but not decisive. Embed the five-qubit perfect code into qutrit planes and add two spectator positions in an arbitrary joint pure state. The five active positions have one-site purity $1/2$ and energy zero, so the seven-site energy stays zero. If the spectator pair has one-site purity $u\in[1/3,1]$, then $A_1=1/2+6u$ sweeps the whole interval $[5/2,13/2]$ with real zero-energy codes.

## 7. Four-copy extensions on coarse regions

Let $|J_U\rangle=(|0\rangle U|0\rangle+|1\rangle U|1\rangle)/\sqrt2$ be the normalised Choi vector of a rank-two code. Partition the seven physical positions into regions $A$ and $B$ of sizes $k$ and $7-k$, retaining the logical reference $R$. Within each region we allow only a common permutation of all copies. Since the candidate was position averaged, $k=1,2,3$ covers all nontrivial two-region sizes.

For each $k$ the verification package constructs a four-copy positive matrix supported on the symmetric subspace of the four complete $RAB$ systems. It matches the candidate moments on the first three copies under arbitrary $S_3$ permutations of $R$, $A$ and $B$, and imposes the reference marginal and erasure-decoupling conditions. Positivity is checked after transposing one or two complete copies.

| region sizes | usable sectors | blocks, one transpose | blocks, two transposes |
|---|---:|---:|---:|
| $1+6$ | 23 | 60 | 90 |
| $2+5$ | 26 | 75 | 108 |
| $3+4$ | 26 | 75 | 108 |

The check is exact elimination on 516 integer matrix blocks. A second family of five certificates treats three physical regions with unordered sizes $1+1+5$, $1+2+4$, $1+3+3$ and $2+2+3$; the last is also tested in the order $2+3+2$. For example $R+2+3+2$ uses 329 rational coordinates and 192 positive matrix blocks, matches 126 three-copy marginal or trace identities, and satisfies 292 copy-wise decoupling identities. These five certificates test positivity only.

The reconstruction uses Schur-Weyl duality. For local dimensions $d=2$, $3^k$ and $3^{7-k}$, each sector is labelled by partitions $\lambda,\mu,\nu$ of $S_4$. The multiplicity of the simultaneous trivial representation is
\[
\tfrac1{24}\sum_{g\in S_4}\chi_\lambda(g)\chi_\mu(g)\chi_\nu(g),
\]
and equals one for every triple that occurs. The expectation on region permutations $h,j$ is
\[
\tfrac1{24}\sum_{g\in S_4}\chi_\lambda(g)\chi_\mu(gh)\chi_\nu(gj).
\]
Partial transposition is checked with the dual elements
\[
D_g=\tfrac1{24^2}\sum_{h\in S_4}\sum_{\ell(\lambda)\le d}
\frac{f_\lambda^2}{\dim U_\lambda(d)}\chi_\lambda(hg)\,U_h ,
\qquad f_\lambda=\chi_\lambda(e).
\]
Positive and negative highest-weight vectors are built from Young diagrams and Weyl's dimension formula confirms that all local representation spaces are accounted for. All eliminations are integer operations.

**Limitation.** These certificates do not prove a global four-copy extension. Coarse graining discards relative permutations of positions inside a region, and the three rows need not come from one position-resolved four-copy moment table. The four-copy PPT property of the three-region certificates is likewise not established.

## 8. Conditional-measurement cross-check

Project the spectator positions of the first two copies onto a common pure state, leave $k\le3$ active positions, and use a positive measurement on the third copy to weight branches. Because the first two copies use rank-one postselection, the conditional physical state still has rank at most two, so the published endpoint theorem for at most three positions gives a necessary test. The candidate passes on all 104 compressed sectors, 78 of which involve spectator entangled pairs.

A second continuous family projects all $7-k$ spectator positions onto $\sum_{a=0}^2 s_a|a\rangle^{\otimes(7-k)}$ with arbitrary nonzero complex amplitudes and arbitrary local bases. The candidate also passes this family and arbitrary third-copy positive measurements. The proof uses local diagonal-phase symmetry to reduce the third-copy operator to scalars and one $3\times3$ block; the verifier checks polynomial coefficients in $|s_a|$ exactly. This test uses the published three-copy endpoint result as an external input, independent of Theorem 1.

## 9. Scope and limitations

Theorem 1 is a genuine statement about a class of physical codes, proved without external finite-copy endpoint certificates. Sections 6 to 8 are diagnostics of a formal moment model. Passing them does not construct a physical state or code that realises energy $-\tfrac14$. The best proved lower bound for all real seven-position two-erasure codes remains
\[
e_{\rm code}\ge
-\frac{5533445778299495981526801628852883}
{8601600000000000000000000000000000}\approx-0.6433042432,
\]
as derived in `ThreeCopies.md`. Whether the formal $-\tfrac14$ point admits a real realisation is open.

A targeted priority search for the exact theorem and the constant thirteen has not been completed. The CSS framework and the Weyl-weight identity are classical, and related bounds for restricted code families may exist in the quantum-code literature under different terminology. The present claim is that the statement, the enumeration and the extremal code are verified here, not that they are new. Bibliographic details for CSS codes and Weyl dimension formulas remain to be collected before any external submission.

## 10. Reproducibility

The verification package `Werner-负四分之一候选的四份延拓与七位置CSS界-验证包.zip` accompanies the Chinese source. Extract it into a local directory and run, with Python 3.10 or later:

```
python four_code/check_css7.py
python four_code/check_thresholds.py
python four_bridge/exact_regional.py
python four_rep/verify_threeblocks.py
python verify_all.py
```

Expected output of `check_css7.py` is one line per $k$ ending with `4 41 8304 0 (56862, 4, (2, 22, 36), (1, 2, 2, 1), 16767, (23328, 23328, 23328, 23328))`. The threshold script prints the three rational bounds and their decimal values shown in Section 6. The region and three-region verifiers print the block counts and pass without assertion errors; `verify_all.py` is the aggregate entry point. NumPy is needed only for the aggregate runner, not for the integer enumerators.

| Check | Trust level |
|---|---|
| CSS enumeration and extremal weights | Exact integer enumeration, hand-checkable from $G_X$ and $G_Z$ |
| One-site spectral certificates | Exact rational elimination with rounded conservative thresholds |
| Two- and three-region four-copy certificates | Exact integer or rational elimination, no optimiser |
| Conditional tests | Exact rational arithmetic; external three-copy endpoint input |

The shared script inventory and SHA-256 digests are in `REPRODUCE.md`. Theorem 1 does not use any external finite-copy endpoint certificate.

## 11. References

- Calderbank, A. R. and Shor, P. W., Good quantum error-correcting codes exist, Phys. Rev. A 54, 1098--1105 (1996). doi:10.1103/PhysRevA.54.1098.
- Shor, P. W. and Laflamme, R., Quantum analog of the MacWilliams identities for classical coding theory, Phys. Rev. Lett. 78, 1600 (1996). doi:10.1103/PhysRevLett.78.1600.
- Dür, W., Cirac, J. I., Lewenstein, M., and Bru{\ss}, D., Distillability and partial transposition in bipartite systems, Phys. Rev. A 61, 062313 (2000). doi:10.1103/PhysRevA.61.062313.
- Knill, E. and Laflamme, R., A theory of quantum error-correcting codes, Phys. Rev. A 55, 900 (1997). doi:10.1103/PhysRevA.55.900.
- Huber, F. and Wyderka, N., Refuting spectral compatibility of quantum marginals, Quantum 9, 1918 (2025). doi:10.22331/q-2025-11-20-1918.
- Tomar, A., public endpoint certificate, Zenodo 23992387. Used only in the conditional tests.

A complete bibliography is in `REFERENCES.bib`. Cross-references: `Overview.md`, `SevenSiteConditionalEncoding.md`, `ThreeCopies.md`.
