# Mathematical Materiality 2.27 — The Orphanage of Light: Phase 2.27 of the ninth archive

> This document covers **phase 2.27**. The ninth archive also carries phases 2.26, 2.28, 2.29 and
> 2.30, each with its own recorded status: for the whole picture, the reading key and the free
> parameters, see [EPISTEMOLOGICAL_PREFACE_v2.27.md](EPISTEMOLOGICAL_PREFACE_v2.27.md).

**The point of this archive is a single one, and it can be checked: the object that Phase 6 of the
2.25 exploration named as missing for a propagating gauge field — a link variable assigned
independently to every edge, not derived as the difference of a node count, with a nonzero
transverse part — was already in the deposit, two documents earlier. It is the flux of the winding
charge defined in the 2.25 Phase 1. A flux is edge data: continuity fixes only its divergence,
and the rest, E − V + 1 components on a lattice, is invisible to any node count. From there, with
one assumption reduced to the imported metric, Maxwell's equations, two polarizations and a
massless front follow, verified by 61 exact and numerical checks. The rest of this document
records what is established, at which level, and what remains free.**

## Abstract

This archive takes up the 2.25 obstruction: no propagating antisymmetric tensor from a scalar
count. Three documents and eleven scripts. It shows that the link variable with a transverse part required by the obstruction is the
flux of the winding charge of Phase 1, and takes its Hodge decomposition: differences of node
counts (the obstruction, which is the gauge orbit) ⊕ plaquette circulations (where the field lives)
⊕ defect holonomies (the integer residue of Phase 6). With the flux updated by the same retarded
kernel as the count, the potential of a translating charge is a four-vector, A^μ = q u^μ/(u·R); the
field strength F = dτ_ret ∧ ω is the wedge product of the gradient of the update label with a
one-form transported along the front, not the commutator of derivatives of a scalar; it satisfies
the Bianchi identity and Maxwell's equations with residue exactly zero in rational arithmetic;
its radiated part is null and transverse, falls as 1/r, and has rank two. The single assumption,
the covariance of the update kernel, is reduced to the imported metric alone: the second-order
Lorentz invariants on a vector are two (a□ + b∂∂), the autonomy of the count kernel of the 2.25
epilogue removes b, and the Hodge Laplacian on edges coincides with the componentwise lattice
Laplacian; the gauge-orbit coefficient is invisible in F and fixed by Gauss's law, while the
transverse cone fixes the other. Masslessness of the front follows from relational indifference
and periodicity: every local gauge-invariant quadratic form on a periodic cubic lattice has zero
gap, and the reflection-even forms reduce in the continuum to the Maxwell term. On the 3+1 cubic
lattice the propagating plaquette modes are exactly two per wave vector, and two loop currents
with zero charge density radiate the two polarizations with the angular law of magnetic-dipole
radiation. The retarded update is variational: it is the Euler-Lagrange equation of a lattice
plaquette action, whose discrete time-translation charge obeys an exact energy-balance identity
(residue 0 symbolic, 10⁻¹⁶ numerical), and the amplitude of the transverse part obeys the exact
sine law |B| = |∇χ| β sin θ, vanishing exactly and only where the count gradient is parallel to
the translation velocity.

## Architecture

| Block | Result | Level | Free or declared |
|---|---|---|---|
| **Helicity lemma** (script C) | No local, linear, covariant operator takes the helicity 0 of a scalar into ±1; in Fourier space Schwarz's identity is k∧k = 0. Exits: a vector datum of the source (the charge's velocity), or bilinear forms off the massless shell. | 1 | — |
| **Line 3, the defect** (script D) | The gradient of a winding phase is purely transverse (zero divergence, vector potential −w ln r); in 2+1 the duality is exact: □θ = 0 is the Bianchi identity, Schwarz's commutator on the defect is Gauss's law, the vortex is the charge. In 3+1 the dual has one degree of freedom and the point defect is a static monopole. | 1 | Supplies the conserved source, not the polarizations. |
| **Line 2, the cell** (script E) | The orientation of the 2-cells is what makes F antisymmetric, and it is a convention; a director yields the 't Hooft tensor, bilinear: no linear photon; the hedgehog is the monopole. | 1 | Reappears in line 1 as the condition ∇χ ∦ β. |
| **Line 1, discrete** (script A) | On 8×8: d1·d0 = 0 as an integer identity; E = (V−1) + P + b₁; 49 node-blind dimensions; a single hop is 49 % node-blind; two paths with the same node history differ by a circulation with nonzero plaquette curvature on 24 cells; with one cell removed, the integer holonomy of Phase 6 appears as the harmonic component. | 1 | — |
| **Line 1, continuum 3+1** (script B) | F = dτ∧ω, dF = 0, ∂F = 0 off the world line, null and transverse compensation part in 1/ρ, rank 2 with the line-of-sight acceleration in the kernel, B = ∇χ×β + χ∇τ×β̇: residue **exactly 0** in rational arithmetic at four points of the constraint surface; uniform motion in closed symbolic form; the scalar update gives F_ij ≡ 0. | 1, given the assumption | The assumption: the flux is updated with the same retarded kernel as the count. |
| **Line 1, 2+1 lattice** (script F) | The node-sector plaquette stays at 10⁻¹⁹ at all times; F = d1A is zero before the charge starts, then propagates at 0.994, causally; a loop with ρ ≡ 0 radiates. | 1 | — |
| **Covariance α = β** (script G) | Lorentz invariants on a vector: none at first order, two at second order; b = 0 from the autonomy of the count; Hodge = −Δ componentwise ⇒ α = β = c₀². Seven 2+1 runs: F independent of β (10⁻¹⁴); Gauss's law preserved iff β = c₀² (residue 0.08 → 0.05 with dt/2 at β = 1; 1.6–1.8 at β = 0.3); the cone is √α at any β (0.712 = √0.5). | 1, given covariance (2) | The assumption drops to Level 2: it rests on the metric imported from the translator alone, like the connection of Phase 1. |
| **Masslessness** (script H) | On a 5³ torus: 13 local gauge-invariant quadratic forms, all with M(0) = 0 (10⁻¹⁴); under O_h two even forms, ω² = c\|k\|² isotropic (exponent 2.000), including d1ᵀd1; one odd helicity form (exponent 1.000) without a covariant counterpart; Σ A² violates gauge invariance and has gap 1; the only gauge-invariant A² is −(q²/2)cos(θ_B − θ_A)A², from the coupling to the reading phase. | 1 | Perimeter named: the Meissner effect where a defined, aligned reading phase exists; in a vacuum of copies the operator is absent. |
| **3+1 cubic lattice** (script I) | For every k ≠ 0 on an 8³ torus: rank d1(k) = 2, rank d2(k) = 1: two propagating modes; eigenvalues {α\|κ\|², α\|κ\|², β\|κ\|²} at 10⁻¹⁵; on L = 131 two loops with ρ ≡ 0: B ⊥ n̂, B ∥ m − (n̂·m)n̂ (cos ≥ 0.992), amplitude ∝ \|m_⊥\| within 0.09, a null conjugate electric field (√(U_E/U_B) = 0.97–1.00), 1/r² within ±4 %. | 1 | — |
| **Plaquette action and Noether** (script J) | S = Σ dt[½\|Δ_tA\|² − ½\|d1A\|² − ½\|d0ᵀA\|² + ⟨J,A⟩]: its Euler-Lagrange equation is the retarded update (symbolic residue 0), and the matrix built from the incidence matrices equals the operator used throughout (difference 0.0). The Noether charge of discrete time translation satisfies E^{n+1/2} − E^{n−1/2} = ⟨J, A^{n+1} − A^{n−1}⟩/2 as an identity (residue 0); energy is exactly conserved (3.0×10⁻¹⁵ in 2+1, 5.7×10⁻¹⁶ in 3+1) against a 2 % drift of the naive energy. | 1 | The plaquette term is the only gauge-invariant one; the Lorenz term is the gauge fixing. |
| **Angular law** (script K) | A = χβ exactly, hence \|B\| = \|∇χ\| β sin θ; closed forms \|B\| = qγβρ/D³, E = qγ(X,y,z)/D³, \|B\|/\|E\| = β sin ψ, tan θ = tan ψ/γ², with the Biot-Savart limit; the transverse part vanishes exactly and only on the axis of motion. For the compensation wave, \|E_rad\| = q\|a\| sin θ_a/ρ in the instantaneous rest frame and the relativistic formula for any β, residue exactly 0, with the line-of-sight acceleration as the exact kernel. On the lattice the sine law holds to 1.6×10⁻¹⁵. | 1 | The constraint ∇χ ∦ β is quantified: the amplitude follows the sine and switches off only where the two vectors are parallel. |

## The outcome, in the deposit's own terms

The 2.25 obstruction stands intact and acquires a name: it is the statement that the node-count
sector is the gauge orbit of the link variable. The same identity dd = 0, read on the dual tensor
of the charge, is the conservation of the Phase 1 current; read on the potential, it is the
homogeneous half of Maxwell's equations. The regularity that closes the scalar sector conserves
the source of the vector sector. Light, in this construction, is not an added entity: it is the
update, on the observer's grid, of the part of the flux that no node count can reconstruct.

**What is untouched.** The coupling constant (the normalisation of the flux against the count)
remains free, by the same Phase 1 argument that leaves the fine-structure constant free; the speed
of the update kernel is the translator's, not derived. The inertia of the 2.25 epilogue stands:
the node count is physical as a scalar potential; its difference is the gauge part. The dynamics
derived here lives on the descriptor lattice and couples to the metric: the exact decoupling of
the gauge sector from f(Y) proved in 2.25 is unchanged. No observational data are analysed in
this version.

**Next steps, named.** The five steps this archive set itself are executed; none is left open.
Outside this version, and named: deriving the covariance of the kernel from the translator itself
(Level 2 → 1), and the coupling to the reading phase as a perimeter (the Meissner effect of the
mass term).
