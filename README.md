# The generic Mordell–Weil group of an ordered difference chain

**Gabriel Magalhães Nunes Guimarães** · [ORCID 0000-0001-6289-2233](https://orcid.org/0000-0001-6289-2233) · Preprint v1.0.0 · 28 December 2026

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25727710.svg)](https://doi.org/10.5281/zenodo.25727710)

This version (v1.0.0) is archived on Zenodo. Version DOI: [10.5281/zenodo.25727710](https://doi.org/10.5281/zenodo.25727710). Concept DOI (all versions): [10.5281/zenodo.25727709](https://doi.org/10.5281/zenodo.25727709). Zenodo record: https://zenodo.org/records/25727710

Repository: [https://github.com/gabrielguimaraessani/rank-57](https://github.com/gabrielguimaraessani/rank-57) · License: [CC BY 4.0](LICENSE)

Computer-assisted preprint. Independent mathematical review is pending.

Start with [the six-page brief](rank-57.pdf). This folder contains the longer arguments, all new checks and the earlier inputs. It was prepared with ChatGPT and Codex for mathematical review. It makes no priority claim. This is version 1.0.0 of the preprint, released in the public repository [gabrielguimaraessani/rank-57](https://github.com/gabrielguimaraessani/rank-57).

## Proposed conclusions

For the genus-321 curve of three-layer explanations of nine algebraically independent observations, the Jacobian has free Mordell–Weil group of rank 57 over the rational observation field. Extending the constants to a field containing the square root of five raises the rank to 62. The argument treats algebraic extensions of the rationals. The five conjugate pairs give five independent differences. Over the rational observation field the twist by 5 has rank five, and all other nontrivial constant quadratic twists have trivial group.

A generic generating tuple adds one free generator. Outside a density-zero exception in the parameter boxes, a second regular rational explanation requires specialized rank at least 59. This last deduction uses Dogra’s good-reduction result. The frequency of the jump and unrestricted Hilbert-generic uniqueness with nine numerical observations remain unresolved.

## Reading order and dependency map

1. [RANK.md](RANK.md) proves the matching arithmetic bounds and describes the nonvanishing certificates. [GENERATORS.md](GENERATORS.md) gives a spanning set over the rationals. These use the earlier notes under `rank/` and [arith/orbits.md](arith/orbits.md).
2. [SPLITS.md](SPLITS.md) proves the double contact that changes the upper estimate from 58 to 57. [POLES.md](POLES.md), [CUT13.md](CUT13.md), [FIVE.md](FIVE.md) and [THREE.md](THREE.md) construct the remaining divisors. A label such as 25 means equality of entries 2 and 5 in a zero-based row of eight polarized values.
3. [LABELS.md](LABELS.md) and [CONSTANTS.md](CONSTANTS.md) control all extensions of algebraic constants. The term “extended constants” always leaves the observations transcendental. It never means taking the algebraic closure of the full observation field.
4. [INTEGRAL.md](INTEGRAL.md) replaces one of the cuts used in the rank test and proves integral generation. [INDEX.md](INDEX.md) explains why the original degree-corrected witnesses would give a proper sublattice.
5. [MARKS.md](MARKS.md) addresses endomorphisms, generic points, twists and numerical specialization. It contains links to the external inputs. The scalar-endomorphism test is needed for the exact increment per generic point. Neither it nor Dogra’s theorem is required for the unmarked ranks.

The reference folders retain earlier estimates in their historical context. The earlier estimate of 43 new points becomes 42. The arithmetic count on the coincidence lines is 76 and the upper bound 57. The old estimates of 94, 75, 77 and 58 in intermediate notes or printed messages should be read at their respective stages. The old threshold of at least 39 in `rank/BOUNDS.md` is superseded by 59 in [MARKS.md](MARKS.md).

### Earlier mathematical inputs

The original v1.0.0 repository archives by Gabriel Magalhães Nunes Guimarães are included unchanged under [background](background/) with their own citation records and [CC BY 4.0 text](background/LICENSE). Some earlier routines and notes have been reused or adapted. No new authorship or license assignment is made by this release.

- [Arithmetic Identifiability of Ordered Rational Difference Chains](background/sequence-arithmetic-v1.0.0.zip), v1.0.0, gives the recurrence and basic identifiability model. Published at [https://github.com/gabrielguimaraessani/sequence-arithmetic](https://github.com/gabrielguimaraessani/sequence-arithmetic); Zenodo version DOI [10.5281/zenodo.25724338](https://doi.org/10.5281/zenodo.25724338), concept DOI [10.5281/zenodo.25724337](https://doi.org/10.5281/zenodo.25724337).
- [Gonality, Rigidity and Rational Points for Ordered Difference Chains](background/nine-term-rigidity-v1.0.0.zip), v1.0.0, supplies the plane model and genus, lifting of singularities and adjoints, classification of rational plane points, exclusion of a second regular section and geometric rigidity. All paths beginning with `focus/` or `depth/` refer to this archive. See in particular `depth/audit/AUDIT.md`, `depth/rat/COUNT.md`, `focus/collision/NODES.md`, `focus/sections/ADJOINTS.md`, and `depth/section/IDENTIFICATION.md`. Published at [https://github.com/gabrielguimaraessani/nine-term-rigidity](https://github.com/gabrielguimaraessani/nine-term-rigidity); Zenodo version DOI [10.5281/zenodo.25724452](https://doi.org/10.5281/zenodo.25724452), concept DOI [10.5281/zenodo.25724451](https://doi.org/10.5281/zenodo.25724451).
- The previous residue method is reproduced in [rank/RESIDUES.md](rank/RESIDUES.md). Its local expansions, independent observation perturbations and unit-pivot lifts are part of the proof. The new calculations do not replace independent review of those steps.

## Reproduction on Linux with Python 3.12

Check the archive before changing files. The integral determinant needs only the standard library.

```bash
sha256sum --check --quiet SHA256SUMS
python3.12 -B integral.py
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -B verify.py
```

The mathematical programs require only Python and python-flint 0.9.0. Keep assertions enabled. The eight-program suite takes about three minutes on the test host. The line calculation uses three workers. The two embedded background archives need no extraction for the new checks. The suite does not rerun all older manuscript programs. The scripts run offline after installation.

| Invocation | Purpose |
| --- | --- |
| `python -B integral.py` | Integer determinant +1 for integral elimination, checked separately |
| `python -B verify.py --quick` | Two short valuation and generator checks |
| `python -B verify.py --basis` | Recompute all four residue tests from the nine-entry reference row |
| `python -B verify.py` | All eight programs, including line structure and the period calculation |
| `python -B plot.py` then `python -B build.py` | Regenerate the basis chart and the Typst brief |

The expected computations are recorded in [verification.log](verification.log) and [integral.log](integral.log). The modular ranks are 845, 879, 880 and 845 with exactly that many columns. The large matrices are built in memory from the prescribed row. No cached matrix, rounded numerical input or online solver is used. The chart in [basis-counts.png](basis-counts.png) displays counts from the integral list. PDF and image hashes may change across rendering environments.

## Scope of the audit

The finite checks verify identities, degree patterns, unit tests, valuations and matrix ranks. The characteristic-zero comparison also requires the proofs in the notes. In particular, a factor repeated in reduction alone would not prove a repeated factor in the generic fibre. A deficient rank after reduction alone would not give a characteristic-zero relation. This package uses a formal arc for the contact and full-column-rank minors for independence.

## Citation and license

Please cite this preprint using [CITATION.cff](CITATION.cff) or [CITATION.bib](CITATION.bib). The paper, notes, figures, code and data in this release are distributed under [CC BY 4.0](LICENSE). The earlier inputs under `background/` retain their own citation records and license text.
