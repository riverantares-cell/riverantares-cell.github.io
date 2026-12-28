# Mathematical Materiality 2.27.1

Ugo Lanciano · Independent researcher, Locri, Italy
ORCID [0009-0008-7618-9635](https://orcid.org/0009-0008-7618-9635)
Research report · Contents: 8 September 2026

**Version 2.27.1 (25 December 2026).** The wording of ten texts is corrected; numbers, programs and results are those of 2.27. One inherited archive,
`MM_controlli_2.21_20260906.zip`, is not repeated here: it stays in [version 2.27](https://doi.org/10.5281/zenodo.22667516). The files keep 2.27 in their names.

## Introduction to the deposit

[English presentation - version 6 (PDF)](PRESENTAZIONE_ZENODO_2.27_EN_6.pdf). Three introductory pages: a different starting point, the main ideas, and the distinction between results, assumptions and open questions. The “Not a simulation” box clarifies the ontological meaning of the relational network.

## What this is

Mathematical Materiality proposes a relational reading of physical quantities and develops
explicit physical hypotheses through which that reading can be tested. The adopted relativistic
vehicle is AeST. The programme is organised in research directions; each carries a result, a
stated range of validity and a next step.

Version 2.27 continues the [2.25 release of 7 September 2026](https://doi.org/10.5281/zenodo.22649040),
whose eight archives are inherited unchanged, and adds one archive that stands apart from the
observational programme and continues the descriptor exploration of 2.25. Phase 6 of that
exploration proved that no propagating antisymmetric field-strength tensor can be built from a
scalar count and named what would be needed: a link variable assigned to every edge, not the
difference of a node count, with a nonzero transverse part. **The new archive identifies that
object with the flux of the winding charge already defined in the 2.25 Phase 1**, derives its
retarded update (Maxwell's equations, two polarizations, zero mass), and reduces its single
assumption — the covariance of the update kernel — to the metric imported from the translator.

The same archive carries the rest of the theoretical programme opened after 2.25: phases 2.26
(quantum foundation), 2.28 (hierarchy of scales), 2.29 (spin) and 2.30 (assembly). **434 checks
for the original five phases**, reproduced by one command, each phase carrying the status its own scripts recorded:

| Phase | Checks | Recorded status |
|---|---|---|
| **2.27** — the transverse vector | 61/61 | **Sealed.** Maxwell, two polarizations, masslessness, a variational plaquette action, the exact angular law. |
| **2.26** — quantum foundation | 92/92 | **Not sealed** for the full derivation: the necessary selection of least action is not derived. |
| **2.28** — hierarchy of scales | 80/80 | **Sealed as a calibrated model** at the postulated 30 pc plateau: the value is an input, not a prediction. |
| **2.29** — spin | 166/166 | **Algebraic architecture sealed, conditional on the adopted postulates**; the physical selection of spin is not covered. |
| **2.30** — assembly | 35/35 | **Modular seal** for the combinatorial kernel only; three interfaces remain open. |

Before anything else, read [EPISTEMOLOGICAL_PREFACE_v2.27.md](EPISTEMOLOGICAL_PREFACE_v2.27.md):
it gives the reading key, the free parameters by name, and the fastest way to catch the record
out. The coupling constant, the update speed and the 30-parsec cell remain free, as in 2.25; the
exact decoupling of the gauge sector from f(Y) is unchanged. Note on numbering: 2.26, 2.28, 2.29
and 2.30 are **phases of the research programme**, not deposit versions; the deposit version is
2.27.

## The Classical Limit: A Postulate, Not a Theorem

**The 2.26–2.30 bridge adds 537/537 exact checks.** The result defines the deductive scope of the model: gauge covariance, the quadratic energy balance of Phase 2.27, and the finite-capacity cutoff of Phase 2.28 do not necessarily select Filter A. Explicit Filter B constructions mix minimal and deviating histories with common endpoints while preserving these conditions. These tests concern the stated operators and identities; they are not a new validation of cosmological laws or of quantum mechanics as a whole.

**The observer's role.** Separating minimal from deviating histories remains a **Level 3 Observer Postulate**, adopted in the modular Master Equation. In NUMERI terminology, the author attributes this choice to the biological/computational operation of the Descriptive Mechanism, Mdc Sapiens. That attribution is the adopted interpretation of the postulate; the calculation does not establish its biological origin. The mathematical result is that the examined interfaces do not select A.

**The holonomy condition.** For paired paths with equal counts and opposite spin transports:

\[
\mathcal A_\gamma+\mathcal A_{\iota\gamma}
=e^{iN}U_\gamma\bigl(W_\gamma-W_{\iota\gamma}\bigr).
\]

Exact cancellation of an individual pair requires and, for invertible transports, is equivalent to \(W_\gamma=W_{\iota\gamma}\). For \(M_m\) deviating paths, \(u_m\) unpaired paths, and \(\delta_m=\max_{\rm pairs}|W_\gamma-W_{\iota\gamma}|\), the Filter A average obeys:

\[
\|K_{D,m}^{(A)}\|\leq
\frac{u_m}{M_m}+\frac{M_m-u_m}{2M_m}\delta_m.
\]

If \(u_m/M_m\to0\), \(\delta_m\to0\), and the minimal contribution retains magnitude at least \(c>0\), the deviation-to-minimum ratio tends to zero. This is a **proved sufficient condition** for macroscopic suppression through the mechanism studied. Its necessity for every possible path sum is not established: aggregate cancellation may depend on other pairings or interference between pairs.

Here, “relational decoherence” names this suppression of deviating contributions; the result does not derive a general theory of environmental decoherence. A field with holonomy −1 per face supplies the decisive counterexample: it compensates the spin sign and prevents suppression even with A, while respecting gauge identities and a static energy balance with a conserved source.

**Status:** explicit observer postulate; sufficient holonomy criterion proved; necessity of Filter A not derived. The statuses of Phases 2.26 and 2.30 remain unchanged.

The bridge's 537 checks are separate from the original programme's 434: **971 recorded checks across two suites**. Inside the ninth archive, `PONTE_2.26_2.30_FILTRO_A/` contains the report, two test scripts, runner, and outcomes. From the extracted archive root:

```text
python -B verifica_programma.py
python -B PONTE_2.26_2.30_FILTRO_A/verifica_ponte_filtro.py
```

## Results at a glance

| Direction | Status |
|---|---|
| 3, 5 · Tilted background, SPARC | Unchanged from 2.23: condensate response, K₂ < 300 on 132 galaxies. |
| Classical branch beyond SPARC | Unchanged from 2.23: wide binaries, clusters, Solar System, UV completion, condensate coherence — see [RISULTATI_2.27.md](RISULTATI_2.27.md) §3. |
| 8 · Quantum structure | Unchanged from 2.23: Λ_UV < 4.6×10⁻⁵ eV at K₂ = 300. |
| 10 · Relational cell | Unchanged from 2.23: three-phase structure, EFE amplitude the one open defect. |
| 1, 2, 4, 6, 7, 9 | Unchanged from 2.23. |
| Descriptor exploration (2.25, separate archive) | Inherited unchanged: gauge topology and charge quantisation from counting, the obstruction theorem, mass as frozen time. See [SINTESI_DEFINITIVA_DESCRITTORE_2.25.md](SINTESI_DEFINITIVA_DESCRITTORE_2.25.md). |
| **New (2.27, separate archive)** | The transverse vector is the flux of the winding charge (Hodge decomposition of the link variable, with the 2.25 obstruction as the gauge orbit); retarded update gives F = dτ∧ω, Bianchi and Maxwell at residue exactly zero, a null radiated field with two polarizations; α = β = c₀² derived from covariance and count autonomy; masslessness from relational indifference and periodicity; two propagating plaquette modes per wave vector in 3+1, both polarizations measured on a 131³ lattice. See [ORFANOTROFIO_LUCE_2.27.md](ORFANOTROFIO_LUCE_2.27.md) / [README_ABSTRACT_v2.27.md](README_ABSTRACT_v2.27.md). |

The account of the inherited programme is [RISULTATI_2.27.md](RISULTATI_2.27.md); the compact
synthesis is [MANIFESTO_2.27.md](MANIFESTO_2.27.md); the new archive has its own dedicated
summary, [ORFANOTROFIO_LUCE_2.27.md](ORFANOTROFIO_LUCE_2.27.md), kept separate by design — see
[RACCORDO_VERSIONI_2.25_2.27.md](RACCORDO_VERSIONI_2.25_2.27.md) for why.

## Reading order

1. [EPISTEMOLOGICAL_PREFACE_v2.27.md](EPISTEMOLOGICAL_PREFACE_v2.27.md) — how to read this record: the reading key, what is free, what is proved and what is conditional, how to test it. Italian: [MANIFESTO_EPISTEMOLOGICO_2.27.md](MANIFESTO_EPISTEMOLOGICO_2.27.md).
2. [MANIFESTO_2.27.md](MANIFESTO_2.27.md) — the observational manifesto, unchanged from 2.23 plus pointers.
2. [RISULTATI_2.27.md](RISULTATI_2.27.md) — the results, inherited and new.
3. [ORFANOTROFIO_LUCE_2.27.md](ORFANOTROFIO_LUCE_2.27.md) — the new archive, on its own terms; English front matter in [README_ABSTRACT_v2.27.md](README_ABSTRACT_v2.27.md).
4. [SINTESI_DEFINITIVA_DESCRITTORE_2.25.md](SINTESI_DEFINITIVA_DESCRITTORE_2.25.md) — the inherited descriptor exploration, on which the new archive builds.
5. [STATO_NOVE_PUNTI.md](STATO_NOVE_PUNTI.md) — the ten directions of the observational programme, unchanged.
6. [RACCORDO_VERSIONI_2.25_2.27.md](RACCORDO_VERSIONI_2.25_2.27.md), [COSA_AGGIUNGE_2.27_RISPETTO_A_2.25.md](COSA_AGGIUNGE_2.27_RISPETTO_A_2.25.md) — what changed and why it is kept separate.
7. [QUADRO_COMPLESSIVO_MM_2.27.md](QUADRO_COMPLESSIVO_MM_2.27.md), [MODELLO_E_LIMITI_2.27.md](MODELLO_E_LIMITI_2.27.md) — foundations and the regional model.
8. [SCRIPTS.md](SCRIPTS.md), [README_DIPENDENZE.txt](README_DIPENDENZE.txt) — reproduction commands.
9. [PROVENIENZA_2.27.md](PROVENIENZA_2.27.md), [MANIFEST.md](MANIFEST.md) — provenance, inventory, checksums.

From the extracted deposit directory:

```text
python -B verifica_deposito_227.py --archivi
python -B verifica_deposito_227.py --descrittore
python -B verifica_deposito_227.py --programma
python -B audit_programma_220.py
```

## Archives

| Archive | Contents |
|---|---|
| `MM_base_pubblicata_2.18.zip` | The 99 public files of the reference release (inherited). |
| `MM_sviluppo_2.20_snapshot.zip` | Development derivations, source, data, fits and experiments up to 5 September (inherited). |
| `MM_cosmologia_EFT_TDG_2.20.zip` | Tidal-dwarf data and code; CAMB AeST source, spectra and tests; EFT ledger (inherited). |
| `MM_derivazioni_raccordo_20260904_05.zip` | Regional derivations, matching constructions, states and diagnostics (inherited). |
| `MM_validazione_P2_P9_2.20.zip` | Sealed evidence and replay capsule of the paired experiment (inherited). |
| `MM_controlli_2.21_20260906.zip` | Controls of 5–6 September (inherited; in [version 2.27](https://doi.org/10.5281/zenodo.22667516), not repeated here). |
| `MM_cella_relazionale_2.23_20260908.zip` | The 2.23 archive: tilted background, condensate, SPARC scan, classical-branch stress test, quantum structure, relational cell (inherited). |
| `MM_esplorazione_descrittore_2.25_20260907.zip` | The 2.25 archive: nine documents on gauge topology, charge counting, Higgs as protected holonomy, mass-spectrum eigenvalues, the obstruction theorem and the time–mass bridge, with their verifier (inherited). |
| `MM_programma_post_225_2.27_20260908.zip` | **New, separate.** The whole theoretical programme opened after 2.25: phase 2.27 (three documents, eleven scripts, three figures) plus phases 2.26, 2.28, 2.29 and 2.30 in their own subfolders, each with its documents, verification scripts and recorded outcomes. The original runner, `verifica_programma.py`, reproduces 434 checks. The additional bridge folder carries its own 537-check runner and ledger. Neither suite requires external data. |

The eight inherited archives are byte-identical to the published 2.25 files
(`ARCHIVI_EREDITATI_2.25.json`).

## Status

Offered for examination and independent reproduction; not peer reviewed. The new archive is
theory verified numerically, with one assumption stated at its level (covariance of the update
kernel, reduced to the imported metric) and two quantities declared free (the coupling constant,
the update speed); it contains no observational test — see
[ORFANOTROFIO_LUCE_2.27.md](ORFANOTROFIO_LUCE_2.27.md).
Previous public version: [2.25, DOI 10.5281/zenodo.22649040](https://doi.org/10.5281/zenodo.22649040).
Version family: [concept DOI 10.5281/zenodo.21802475](https://doi.org/10.5281/zenodo.21802475).
The version-specific DOI of 2.27 is 10.5281/zenodo.22667516; that of 2.27.1 is the one assigned by Zenodo on publication.
