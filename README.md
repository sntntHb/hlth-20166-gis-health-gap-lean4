# HLTH-20166: Lean 4 Mathematical Model Formalization for HLTH-20166: HLTH-20166: Formal Spatial Accessibility & GIS Health-Gap Theory (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20166-gis-health-gap-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20166-gis-health-gap-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25473229.svg)](https://doi.org/10.5281/zenodo.25473229)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20166** (Kenan Sualp, Asli Cennet Yalim, and Denise Gammonley, *"From Hull-House Maps and Papers to Geographic Information System (GIS) Applications: A Systematic Review for Utilization of GIS in a Social Work Grand Challenge of Closing the Health Gap"*, *Health & Social Work*, Vol. 50, Issue 1, pp. 7–17, 2025; online Dec 2024, `doi:10.1093/hsw/hlae040`).

## Main Formalized Theorems (`GISHealthGapResolution.lean`)
1. `two_step_fca_supply_conservation`: Exact Two-Step Floating Catchment Area (2SFCA) spatial conservation law $\sum_i P_i A_i = \sum_j S_j$ proved via finite double-sum commutation (`finSum_comm`).
2. `maup_aggregation_variance_masking`: Exact Modifiable Areal Unit Problem (MAUP) intra-zone variance-masking identity $P_1(x_1 - \bar{x})^2 + P_2(x_2 - \bar{x})^2 = \frac{P_1 P_2}{P_1 + P_2}(x_1 - x_2)^2 > 0$.
3. `maup_hotspot_masking_iff`: Exact necessary and sufficient condition for coarse spatial aggregation to mask a high-burden hotspot tract ($\bar{x} \le \tau \iff P_1(x_1 - \tau) \le P_2(\tau - x_2)$).
4. `distance_decay_health_desert_penalty` & `gis_siting_equity_optimality`: Exact distance-decay health-desert accessibility penalty and equity-weighted GIS clinic siting optimality.
5. `gis_2sfca_maup_witness`: Concrete verified `RatQ` MAUP hotspot-masking witness.

## Verification
```bash
lean -o GISHealthGapResolution.olean GISHealthGapResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25473229`](https://doi.org/10.5281/zenodo.25473229)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25473228`](https://doi.org/10.5281/zenodo.25473228)

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
