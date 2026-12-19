# AGENTS.md — Li-ion & Na-ion Battery Electrochemistry Workspace

This workspace is configured for **Li-ion and Na-ion battery and electrochemistry research** — spanning literature discovery, crystal/electrolyte modeling, DOE, electrochemical data analysis, publication-grade visualization, and manuscript preparation.

## Scientific & Electrochemical Guardrails

1. **Reference Scales & Units:**
   - Always specify electrochemical potential scales explicitly (`V vs. Li/Li+`, `V vs. Na/Na+`, `V vs. SHE`, or full-cell voltage `V`) and account for the ~0.33 V offset between `Na/Na+` (-2.714 V vs. SHE) and `Li/Li+` (-3.040 V vs. SHE).
   - Keep units explicit and dimensionally consistent (`mAh g^-1`, `mAh cm^-2`, `mg cm^-2`, `Wh kg^-1`, `mS cm^-1`, `cm^2 s^-1`).
2. **Cell Reporting Completeness:**
   - When analyzing cycling data, drafting methods/results, or reviewing claims, check active mass loading (`mg cm^-2`), explicit `1C` definition (`mA g^-1` and `mA cm^-2`), voltage cutoffs, temperature, formation cycles, `N/P` ratio (full cells), `E/S` electrolyte ratio (`uL mAh^-1`), current collector (e.g., Al anode collector in Na-ion vs. Cu in Li-ion), and replicate cell count (`n`).
   - Flag half-cell counter-electrode polarization (especially Na metal half-cells in carbonate electrolytes), Weppner–Huggins GITT misuse across two-phase plateaus, and unvalidated EIS equivalent circuits lacking Kramers–Kronig checks.
3. **Citation & Evidence Integrity:**
   - Never fabricate citations, DOIs, Materials Project IDs, or electrochemical benchmarks. Verify literature leads and bibliography items using `fasttrack-literature`, `paper-lookup`, and `citation-management`.

## Skill Routing Guide

- **Electrochemical diagnostics & cell protocols:** Activate `battery-electrochemistry`
- **Literature scoping, gap saturation & reference verification:** Activate `fasttrack-literature`, `paper-lookup`, and `citation-management`
- **Continuum battery simulation (SPM/SPMe/DFN, GITT, EIS, degradation):** Activate `pybamm`
- **Crystallography, Materials Project, voltage profiles, Pourbaix & phase equilibria:** Activate `pymatgen` and `pycalphad`
- **Electrolyte solvation, additives, kinetics & NMR:** Activate `molecular-dynamics`, `rdkit`, `cantera`, and `nmrglue`
- **Study design, units, EDA & statistics:** Activate `hypothesis-generation`, `experimental-design`, `exploratory-data-analysis`, `uncertainty-and-units`, and `statistical-analysis`
- **Figures, manuscripts & pre-submission review:** Activate `scientific-visualization`, `scientific-writing`, and `peer-review`
