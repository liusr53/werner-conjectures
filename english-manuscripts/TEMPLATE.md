# Manuscript template and rewriting rules

Every file in this directory is an independent English research manuscript. The
goal is review readiness, not journal submission: a referee must be able to read
the statement, follow the proof, find the data, and locate the literature.

## Required structure

1. Title, author placeholder, date, and a one-sentence status line stating that
   the manuscript is unreviewed and that priority is not claimed.
2. Abstract, 120-180 words. State the exact result, the hypothesis, and the
   boundary. No formulas are required in the abstract, but a displayed equation
   is acceptable when it is the main theorem.
3. Section 1 Introduction: the question, what is proved, what is not proved, and
   the relation to the other manuscripts in this collection.
4. Section 2 Setup: notation, normalisation conventions, and the operator or
   code definitions. Every convention that affects a sign or a factor must be
   stated explicitly.
5. Section 3 onwards: theorem with proof. Each proof step must either be
   derived, or cited with an exact reference. Finite computations must be
   described precisely enough to reconstruct: input data, algorithm, and the
   quantity checked. A script name alone is not a proof.
6. A section on scope and limitations. State clearly which conjectures remain
   open, which inputs are external, and which statements are only necessary
   conditions.
7. Reproducibility block: exact commands, expected output, data files, and the
   trust level of each check (kernel recomputation, exact integer check, or
   external certificate).
8. References with complete bibliographic information and DOI or URL where
   available. unfinished searches must be labelled as such.

## Rewriting rules

- Keep every numerical value, formula, and claim faithful to the Chinese source.
  Do not strengthen a result in translation.
- Replace "we have verified by script" with a precise description of what the
  script checks and what it does not check.
- Turn each Chinese section heading into a descriptive English subsection title.
- Preserve the project boundary statements: the general Werner conjecture is
  not proved, no physical counterexample is constructed, formal moment models
  are not physical states, and priority is unconfirmed.
- Use LaTeX-style mathematics in Markdown with `$...$` and `$$...$$`.
- Use sentence case in headings, plain academic English, and no bullet-heavy
  prose where a paragraph reads better.
- Each manuscript must stand alone: define all notation even if it appears in
  another manuscript in this collection.
- Cross-references use manuscript filenames, for example
  `see FiveWordTheorem.md`.

## Naming

| File | Topic |
|---|---|
| FiveWordTheorem.md | one-sided five-word theorem, 108 classes, last four |
| FourWordBound.md | four-word support and the sharp bound |
| GeneralCase.md | general case, solvable families, four-copy bounds |
| TwoSetReduction.md | two-set equivalence and Theta_N |
| PurityAndMoments.md | purity amplification and Haar moments |
| CodeDistance.md | code distance, concatenation, local maximally mixed codes |
| SevenSiteConditionalEncoding.md | conditional encoding inequality and candidate exclusion |
| ThreeCopies.md | three-copy joint criterion and spectral reduction |
| CSSBound.md | seven-qutrit CSS code lower bound and -1/4 extensions |
| Overview.md | English overview of the whole collection |
| REPRODUCE.md | commands, data, hashes, trust levels |
| REFERENCES.bib | shared bibliography
