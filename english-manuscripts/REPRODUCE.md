# Reproducibility statement for the research collection

Author placeholder. Prepared 27 November 2026.

Status: unreviewed reproducibility notes. Priority is not claimed. These notes describe how to check the finite computations that support the manuscripts; they do not certify the analytic derivations or replace independent review.

## 1. Environment

The verification programs were written for Python 3 and use only the standard library (`fractions`, `itertools`, `json`, `math`, `random`, `sys`). The host used for the recorded runs reported Python 3.13.14; the scripts were also run under Python 3.12. No solver is needed to verify a certificate, because the certificates are integer or rational objects and every check is an exact comparison. Semidefinite programs were used only to discover some duals; the discovery stage is outside the verification path.

The optional Lean kernel checks use Lean 4.36.0 and Lake 5.0.0. They cover a subset of the collection, listed in Section 5. They are not required for the Python checks.

All paths below are relative to the package root `Werner-全部成果总包`. Commands are written for a POSIX shell; on Windows, replace `mkdir -p` with `mkdir` and use the same Python invocations.

## 2. Layout and unpacking

Create one directory per archive so that same-named files do not overwrite each other:

```sh
mkdir -p pkg
for z in *.zip; do
  d="pkg/$(basename "$z" .zip)"
  mkdir -p "$d"
  unzip -q "$z" -d "$d"
done
```

The archive `Werner-研究成果总档案.zip` contains 290 files and its own `SHA256SUMS.txt`. It is a historical snapshot; the ten smaller verification packages are the preferred entry points.

## 3. Commands and expected checks

The table lists the default entry point of each package, what is actually checked, and the trust level of the check.

| Package | Command | Quantity checked | Trust level |
|---|---|---|---|
| Four-word and five-word base | `python verify_werner.py && python verify_werner_parity.py && python verify_werner_104.py && python recheck_werner_coefficients.py` | Tensor entries, parity classes, 104 short certificates, and independent coefficient recomputation | Exact integer arithmetic |
| Final four classes | `python verify_werner_final_four.py` | Degree-seven coefficients for classes 17, 21, 42, 53; total 225,616 and minimal margins | Exact integer arithmetic |
| General case | `(cd pkg/Werner-一般情形验证包 && python run_all.py)` | Support bounds, activation identities, exact bounds, spectra, stabiliser and four-input checks | Exact rational or integer arithmetic; Tomar data external |
| Two-set reduction | `(cd pkg/Werner-二集合归约验证包 && python verify_real_flags.py && python check_boolean_encoding.py && python boolean_obstructions.py && python werner_shell_search.py)` | Boolean encoding, real-flag identities, small-shell obstructions | Exact arithmetic |
| Purity and moments | `(cd pkg/Werner-纯度与矩判据验证包 && python run_all.py)` | Purity amplification, permutation-moment identities, geometric disk and distinct-centre checks | Exact rational arithmetic |
| Code distance | `(cd pkg/Werner-量子纠错码归约验证包 && python run_all.py)` | Swap-polynomial identities, flag checks, ancilla certificate | Exact arithmetic; analytic reduction not checked |
| Local maximally mixed codes | `(cd pkg/Werner-局部最大混合码验证包 && python run_all.py)` | Uniformity rate, pure bounds, shortening identities, reference erasure | Exact linear programming over rationals |
| Conditional encoding | `(cd pkg/Werner-反对称条件编码验证包 && python run_all.py)` | 14-by-14 rational system, second fibre inequality, joint residual, nested fibre | Exact rational elimination |
| Three-copy criterion | `(cd pkg/Werner-三份编码态的联合判据与任意层数的界-验证包 && python verify_all.py)` | 153 permutation moments, short inequality, Schmidt bound, lower bounds, spectral pairs and nine-replica obstruction | Exact rational elimination; SDP duals are inputs |
| CSS bound | `(cd pkg/Werner-负四分之一候选的四份延拓与七位置CSS界-验证包 && python verify_all.py)` | Seven-qutrit CSS enumeration, threshold checks, region certificates, four-bridge and three-block data | Exact integer arithmetic |
| Independent routes | `(cd pkg/Werner-独立路线验证包 && python run_all.py)` | Ray anchors, simplex and rectangle certificates, curvature and cone checks | Exact rational arithmetic |
| Seven-site review draft | `(cd pkg/Werner-seven-site-paper-review-draft && python supplement/run_all.py)` | Conditional cut, antisymmetric fibre, joint residual, nested fibre | Exact rational elimination |

A successful run exits with status zero and no assertion failure. Most scripts print a short summary such as the number of cases checked or the value of a residual; the exact wording is not part of the contract. The recorded integration run on 27 November 2026 executed the default entry points of all ten verification packages and the seven-site supplement successfully. The commands above reproduce those runs on a clean extraction.

Scripts that print counts are verifying finite algebra only. In particular, a check of $69$ equalities and $949$ inequalities verifies those displayed inequalities; it does not prove that a formal moment point comes from a real encoding matrix.

## 4. Hashes

SHA-256 digests of the top-level artifacts:

```
42b53c677ccbdb3e468daf4c0c27ebd6a797e5930fbea5ce1aee1ecf374e41ff  00-总索引.md
8de087b16479f870ef81ecad86c62c142fde0e1a6ccd7acbbb64530fc039beb8  Werner-108类精确验证包.zip
75be90ca150204631ba132ff0a3f56183649b15dcd0e370ac6344e6a54e9b4be  Werner-seven-site-paper-review-draft.zip
184c81cfac562277d31934a200a10d7efdfeaefdaa34466090843cc92cd88f48  Werner-一般情形验证包.zip
b66c8765e7f016d823f8401f2edf28c43e5196da245f4514e694943a67e95e8e  Werner-三份编码态的联合判据与任意层数的界-验证包.zip
94563841498192726a7f96159c3355e91c867b6af360aaa673f53736195375e0  Werner-二集合归约验证包.zip
bba03ef36437594a948c3dc78450e3bff205e3917bf9baeca701265f9cf5208a  Werner-单侧五词定理完整验证包.zip
1befd36e829a1363da76379aba29dad70a3adf4424085213287d063b1f7d3db3  Werner-反对称条件编码验证包.zip
e1376e42c343a15f61f26642208a9c1c9cfa15d45262add3beeaa036c07cb35f  Werner-局部最大混合码验证包.zip
3f0f530599090949341796454b2d3afb770dbc73b26e767cfa7ede3c213c5d39  Werner-独立路线验证包.zip
2bca583d6b69af76e0bb01b92fb28112fc2cb3e35d5a008b1fcf57e0a315d235  Werner-研究成果总档案.zip
149aa59417730b7d1ee9d7967ef7ad90eaecdfc55358cdda75ae6c30e6dfa7d4  Werner-纯度与矩判据验证包.zip
0c7b53c890e6d35eefd86ed3943f5c9334b31938ad47e3b9119ed76415f450e1  Werner-负四分之一候选的四份延拓与七位置CSS界-验证包.zip
5fb1f051a024bed8e2c319c8cbd274cca5339584fd8bc8e9afb68c2768f31df2  Werner-量子纠错码归约验证包.zip
14082bb5cb73328ad87e125c18e934014c2c2e02a02e21dee15152f210d6078e  Werner-研究成果总报告.md
8de8df37644bc13632e787911ca259e40a8e679b167ac30fb89d399e66b205ef  werner_104_certificates.json
2a1a7882924b3820c772f1b328fea3f1641a1f6f5ee8e91145ee7f44bc331b22  五词剩余支撑.txt
```

Verify a digest with `sha256sum <file>` or `certutil -hashfile <file> SHA256` on Windows. The historical archive also contains `SHA256SUMS.txt` for its internal files.

## 5. Kernel checks and their coverage

The Lean project at `werner猜想/lean` compiles with `lake build` and was audited with `tools/audit.lean`. The checked material includes the basic tensor and swap definitions, the four-word and five-word examples, the 108-class residuals, the seven-site Choi equalities and inequalities, and the packed final-four coefficient certificates. `#print axioms` showed no custom axioms for the finite certificate theorems; a few auxiliary propositions depend only on `propext`.

This coverage is partial. It does not include the analytic derivations in the manuscripts, the Tomar external certificate, the SDP discovery stage, the purity-amplification proof in full generality, or every item in the independent-routes package. Do not describe the collection as wholly formally verified.

## 6. Known limitations of the reproduction path

First, all scripts originate from the same author. An independent implementation of at least one central certificate is still required before external submission. Second, the review-draft archive contains `__pycache__` directories; remove them before distributing supplement material. Third, several preprints and Zenodo records cited in the manuscripts have not been checked for publication status or priority. Fourth, the four-copy lower bound uses Tomar's 4,893-block certificate as an external input; only the surrounding normalisation and rational comparisons were checked locally. Fifth, the formal $-\tfrac14$ point satisfies displayed moment constraints but has not been lifted to a real code mixture.

## References

See `REFERENCES.bib` for the shared bibliography.
