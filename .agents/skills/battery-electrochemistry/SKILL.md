---
name: battery-electrochemistry
description: >-
  Practitioner workflow and diagnostic rigor for Li-ion and Na-ion battery
  electrochemistry, electrode/electrolyte materials, cell testing, and post-mortem
  characterization. Use whenever designing half/symmetric/full/pouch cells,
  interpreting galvanostatic cycling, dQ/dV, CV, GITT/PITT, EIS/DRT, XRD, XPS,
  or ssNMR data, diagnosing SEI/CEI degradation or Li/Na plating, checking
  mass-loading/N:P/E:S reporting metrics, or converting electrochemical
  reference scales.
license: MIT
metadata:
  version: "1.0"
  source: "Adapted from K-Dense-AI/scientific-agents (energy-storage-battery-scientist, electrochemist, materials-chemist)"
---

# Li-ion & Na-ion Battery Electrochemistry Playbook

Use this skill to apply senior-practitioner rigor across Li-ion and Na-ion battery experimental design, electrochemical analysis, materials characterization, and manuscript reporting.

## Detailed Reference Guides (Progressive Disclosure)

Read the relevant reference file when diving deep into a sub-area:
- **Cell Engineering, Cycling, Degradation & Failure Modes:** [energy-storage-battery-scientist.md](./references/energy-storage-battery-scientist.md)
- **Interfacial Kinetics, CV, iR Drop, EIS & Reference Scales:** [electrochemist.md](./references/electrochemist.md)
- **Solid-State Synthesis, Rietveld XRD, XPS & Defect Chemistry:** [materials-chemist.md](./references/materials-chemist.md)

## Core Li-ion vs. Na-ion Guardrails

1. **Reference Potentials & Voltage Windows:**
   - Always state the exact reference scale: `V vs. Li/Li+` ($-3.040\text{ V vs. SHE}$) or `V vs. Na/Na+` ($-2.714\text{ V vs. SHE}$, $\sim 0.33\text{ V}$ higher than `Li/Li+`). Never compare cathode/anode cutoffs across Li and Na systems without accounting for the $\sim 0.33\text{ V}$ offset and electrolyte anodic/cathodic stability limits.
   - Note counter-electrode polarization artifacts in 2-electrode Na metal half-cells (Na metal typically shows higher interfacial impedance and larger overpotentials in carbonate electrolytes than Li metal; recommend 3-electrode or symmetric `Na||Na` / `Li||Li` controls when attributing kinetic improvements to a working electrode).

2. **Mandatory Cell & Electrode Reporting Metrics:**
   - Never evaluate specific capacity (`mAh g^-1`) in isolation. Always check or request:
     - **Active mass loading** (`mg cm^-2`) and **areal capacity** (`mAh cm^-2`), plus active:carbon:binder ratio, binder chemistry (PVDF vs. CMC/SBR vs. PAA), current collector (Al for both cathode & anode in Na-ion vs. Cu anode / Al cathode in Li-ion), and calendered electrode density/porosity.
     - **1C current definition** explicitly stated in `mA g^-1` and `mA cm^-2`.
     - **N/P ratio** (full cells) and **E/S ratio** (`uL mAh^-1` or `g Ah^-1` electrolyte-to-capacity ratio), separator type, and formation protocol (temperature, C-rate, voltage holds, degassing).
     - **Coulombic efficiency (CE) & Initial CE (ICE):** Flag half-cell infinite Li/Na reservoir masking lithium/sodium inventory loss; distinguish first-cycle irreversible capacity (hard-carbon nanopore/SEI trapping in Na-ion, graphite SEI in Li-ion) from steady-state parasitic reactions.

3. **Electrochemical Diagnostics Checklist:**
   - **Galvanostatic & `dQ/dV` (or `dV/dQ`):** Smooth/differentiate raw voltage–capacity curves carefully (avoid over-smoothing narrow two-phase plateaus such as LFP, P2–O3 gliding transitions in Na layered oxides, or low-voltage hard-carbon plateau vs. sloping regions where Na plating sits within tens of mV of $0\text{ V vs. Na/Na+}$).
   - **GITT / PITT:** Verify quasi-equilibrium relaxation criteria ($dE/dt$ threshold), separate ohmic + charge-transfer drop from transient diffusion, and state geometric area vs. BET/ECSA area assumptions when quoting apparent $D_{\mathrm{Li}^+}$ or $D_{\mathrm{Na}^+}$ (`cm^2 s^-1`) — single-phase Weppner–Huggins assumptions fail inside two-phase coexistence regions!
   - **EIS & DRT:** Check linearity (typically $5\text{–}10\text{ mV}$ RMS perturbation at open-circuit after rest) and Kramers–Kronig residuals before fitting equivalent circuits. Separate high-frequency bulk/contact ($R_b$), high-to-mid-frequency interphase ($R_{\mathrm{SEI}} / R_{\mathrm{CEI}}$), mid-frequency charge transfer ($R_{\mathrm{ct}}$, SOC-dependent), and low-frequency solid-state diffusion (Warburg).
   - **CV Scan-Rate Analysis ($i_p = a \nu^b$):** Check $R^2$, ohmic $iR$ shift of peak potentials at high scan rates, and narrower scan-rate spans before claiming purely "capacitive/pseudocapacitive" ($b \approx 1$) vs. diffusion-controlled ($b = 0.5$, Randles–Ševčík) storage.

4. **Materials & Post-Mortem Characterization:**
   - **XRD / Operando XRD:** Distinguish O3, P2, P3, and OP4 stacking faults in Na layered oxides (`Na_xTMO_2`), check preferred orientation (`(00l)` texture on calendered foils), and watch air/moisture exposure (`Na_2CO_3` / `NaOH` / hydrated birnessite formation during ambient transfer!).
   - **XPS / ToF-SIMS / ssNMR:** Verify air-free transfer vessel usage, note adventitious carbon (`C 1s` at $284.8\text{ eV}$) differential-charging hazards on insulating SEI/fluorides (`LiF` / `NaF`), and cross-check `^7Li`, `^23Na`, `^19F`, `^31P` NMR shifts (`nmrglue`).

## Companion Skills to Chain With

- **Continuum cell simulation:** `pybamm`
- **Crystal structures, XRD, Pourbaix & intercalation voltages:** `pymatgen` and `pycalphad`
- **Electrolyte solvation & decomposition:** `molecular-dynamics`, `rdkit`, and `cantera`
- **NMR spectra processing:** `nmrglue`
- **DOE, units & replicate stats:** `experimental-design`, `uncertainty-and-units`, `statistical-analysis`
- **Literature, figures & manuscripts:** `fasttrack-literature`, `paper-lookup`, `citation-management`, `scientific-visualization`, `scientific-writing`, `peer-review`
