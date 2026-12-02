# Sub-500 Hz Broadband Acoustic & Vibration Mitigation via Multi-Alloy Fe-SMA Flexures and Graded High-Z Core-Shells

[![Status](https://img.shields.io/badge/Status-Proof%20of%20Concept%20(POC)-teal.svg)](#) 
[![Release](https://img.shields.io/badge/Release-v1.0.0-blue.svg)](https://github.com/Abhishek1033ubuntu/sub500hz-fesma-metamaterial-barrier/releases) 
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/Abhishek1033ubuntu/sub500hz-fesma-metamaterial-barrier/blob/main/LICENSE) 
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-A6CE39.svg)](https://orcid.org/0009-0004-6913-096X) 
[![Python](https://img.shields.io/badge/Python-3.10%2B%20%7C%20NumPy%20%7C%20SciPy-3776AB.svg)](https://github.com/Abhishek1033ubuntu/sub500hz-fesma-metamaterial-barrier/tree/main/src) 
[![CAD](https://img.shields.io/badge/3D%20CAD-OpenSCAD-orange.svg)](https://github.com/Abhishek1033ubuntu/sub500hz-fesma-metamaterial-barrier/tree/main/cad) 
[![Domain](https://img.shields.io/badge/Acoustics-Sub--500%20Hz%20Metamaterials-purple.svg)](#) 
[![AI Collaboration](https://img.shields.io/badge/AI%20Collaboration-Google%20Gemini-4285F4.svg)](#) 
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24759259-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.24759259)  

**Classification:** Research Proof-of-Concept (POC) Simulation & Systems Architecture Study  
**Author:** Abhishek Singh | UIDAI: 9414 9122 9013 
**ORCID:** https://orcid.org/0009-0004-6913-096X  
**GitHub:** https://github.com/Abhishek1033ubuntu  
**AI Collaborative Support:** Google Gemini AI Support Collaboration  

---

## Overview

Lightweight aerospace fuselages and precision equipment enclosures suffer severe broadband acoustic and structural transmission below 500 Hz because passive sound insulation follows the classical acoustic mass-density law, where transmission loss scales logarithmically with frequency and surface mass density. At sub-500 Hz frequencies (wavelengths from 0.686 m at 500 Hz to 17.15 m at 20 Hz), porous absorbers lose effectiveness and conventional rubber gaskets or mounts exhibit modal resonances that amplify vibration before entering mass-controlled roll-off. Achieving attenuation solely by adding panel mass imposes unacceptable weight and volume penalties.

This proof-of-concept study evaluates a passive, solid-state root-source perimeter barrier (Option 3) combining:

1. **Multi-Alloy Fe-SMA Micro-Boundary Flexures:** Three staggered iron-based shape-memory alloy flexures (47.8 Hz, 60.0 Hz, and 85.7 Hz) that dissipate low-frequency structural energy via reversible stress-induced martensitic hysteresis.
2. **Graded High-Z Core-Shell Metamaterial Inclusions:** Five logarithmically graded sintered Tungsten Carbide (WC) spheres encapsulated in micro-cellular foam fluorosilicone shells (147.2 Hz to 413.7 Hz) to generate overlapping negative effective dynamic mass bandgaps.
3. **Felt-Damped 20 mm Double-Wall Cavity:** A 20 mm cavity lined with hydrophobic polyimide or melamine acoustic felt (flow resistance around 1,500 Pa*s/m) and backed by a lightweight interior liner (1.40 kg/m^2) to suppress cavity standing-wave notches while lifting sub-100 Hz airborne isolation.

---

## Five-Stage Engineering Methodology

### Stage 1: Multi-Architecture Screening (20 to 500 Hz)
Benchmarked a baseline homogeneous elastomer gasket against a standalone calculated-width flextensional piezoelectric shunt layer, the passive multi-alloy Fe-SMA plus graded High-Z metamaterial gasket (Option 3), and an integrated tri-modal hybrid stack. Option 3 was selected for primary development because it achieved the lowest resonance amplification (11.52 dB peak vs. 18.48 dB baseline) with zero electronics, zero power draw, and full solid-state reliability.

### Stage 2: Constrained Differential Evolution Optimization & Inverse Sizing
Applied differential evolution optimization across 20 to 500 Hz under a strict 15.0% parasitic mass ceiling (180.00 g added to a 1.20 kg panel). Jointly tuned matrix stiffness (reduced from 0.550 MN/m to 0.160 MN/m), three mode-locked Fe-SMA boundary bands, and a five-stage graded High-Z core cascade, then inverted stiffnesses into physical flexure dimensions and core-shell diameters.

### Stage 3: Compact Core-Shell Packaging & Acoustic STL Benchmark
Replaced stiffer solid shells with micro-cellular foam fluorosilicone shells (shear modulus 0.032 MPa), bringing all five High-Z core-shell outer diameters into a compact 5.13 mm to 15.50 mm range suitable for a 24 mm perimeter channel. Mapped mechanical boundary transmissibility into normal-incidence and diffuse-field Sound Transmission Loss (STL) against the classical mass-density law at equal areal mass.

### Stage 4: Double-Wall Air Cavity & Felt Stabilization
Modeled a 20 mm double-wall cavity and lightweight interior liner (combined areal mass 6.92 kg/m^2) using a 2x2 acoustic transfer-matrix formulation. Identified a coupled cavity resonance dip near 361 Hz under low cavity damping and eliminated it by introducing a 1,500 Pa*s/m acoustic felt damping layer inside the 20 mm gap.

### Stage 5: Full-Lifecycle Fatigue, Thermal Drift & Hazard Stress Test
Evaluated cyclic bending stress on the Fe-SMA flexures and shear strain on the WC core-shells across 10^9 cycles, temperatures from -55 C to +120 C, and 15g shock loads. Incorporated elastomer-tipped mechanical snubber stops, zero-lead sintered Tungsten Carbide cores, closed-cell fluorosilicone encapsulation for Foreign Object Debris (FOD) containment, and Fire, Smoke, and Toxicity (FST) compliant materials.

---

## Key Simulation Results

* **Added Mass Cap:** 180.00 g out of 180.00 g budget (15.00% of 1.20 kg panel mass).
* **Peak Transmissibility:** Reduced from 18.48 dB (baseline rubber) to 7.09 dB (optimized Option 3).
* **0 dB Isolation Crossover:** Shifted from 275.5 Hz (baseline rubber) down to 79.5 Hz.
* **Deep-Band Isolation (120 to 500 Hz):** Average transmissibility of -20.75 dB, reaching -36.86 dB at 500 Hz.
* **Acoustic STL at 500 Hz (Stage 5):** Reaches 36.08 dB at Beginning of Life (20 C, 10^3 cycles) and 36.76 dB at End of Life (120 C, 10^9 cycles), exceeding the 6.92 kg/m^2 classical mass law (28.37 dB) by more than 7.7 dB.
* **Lifecycle Stability:** Maximum acoustic STL drift across 10^9 cycles and thermal aging stays under 0.75 dB, with Fe-SMA fatigue safety factors between 1.99x and 2.86x and 15g core-shell shear strain below 3% (well within the 280% tear limit).

---

## Hardware & CAD Summary

* **Fe-SMA Micro-Boundary Flexures (8 strips per band, 24 total):**
  * Band 1 (Fe-17Mn-5Si-10Cr-4Ni): 47.8 Hz, length 29.60 mm, width 4.00 mm, thickness 0.35 mm, snubber gap 1.92 mm.
  * Band 2 (Fe-28Mn-6Si-5Cr): 60.0 Hz, length 44.01 mm, width 4.50 mm, thickness 0.40 mm, snubber gap 3.43 mm.
  * Band 3 (Fe-14Mn-6Si-9Cr-5Ni): 85.7 Hz, length 40.50 mm, width 5.00 mm, thickness 0.45 mm, snubber gap 2.44 mm.
* **Graded High-Z WC Core-Shells (12 spheres per stage, 60 total):**
  * Stage 1 (147.2 Hz): core diameter 3.63 mm, shell thickness 5.93 mm, outer diameter 15.50 mm.
  * Stage 2 (190.5 Hz): core diameter 3.66 mm, shell thickness 3.52 mm, outer diameter 10.69 mm.
  * Stage 3 (246.7 Hz): core diameter 3.60 mm, shell thickness 2.13 mm, outer diameter 7.86 mm.
  * Stage 4 (319.5 Hz): core diameter 3.60 mm, shell thickness 1.27 mm, outer diameter 6.14 mm.
  * Stage 5 (413.7 Hz): core diameter 3.63 mm, shell thickness 0.75 mm, outer diameter 5.13 mm.

---
## Departure from Classical Mass-Law Scaling

The classical acoustic mass-density law describes an idealized, homogeneous, limp partition where sound transmission loss follows a 6 dB-per-octave trend governed solely by surface mass density and frequency. Because this proof-of-concept barrier introduces internal local resonances (graded Tungsten Carbide core-shells), multi-alloy Fe-SMA boundary damping, and a felt-damped 20 mm double-wall cavity rather than relying on added panel thickness alone, its acoustic response departs from the single-wall mass-law curve across specific sub-500 Hz bands:

* **Single-Wall Regime (Stage 3, 5.52 kg/m^2):** Exceeds the classical normal-incidence mass law above approximately 165 Hz, reaching 35.80 dB at 500 Hz (+9.89 dB above the mass-law reference at that frequency) and eliminating the 195 Hz rubber resonance dip.
* **Felt-Damped Double-Wall Regime (Stage 5, 6.92 kg/m^2 combined):** Reaches 36.08 dB at 500 Hz at Beginning of Life (20 C, 10^3 cycles) and 36.76 dB at End of Life (120 C, 10^9 cycles), compared to 28.37 dB for the classical mass-law baseline at 500 Hz, with under 0.75 dB drift across the simulated lifecycle.
* **Low-Frequency Boundary Trade-Off (< 80 to 100 Hz):** Softened mount compliance lowers structure-borne resonance amplification and shifts the 0 dB mechanical isolation crossover to 79.5 Hz, while low-frequency airborne isolation relies on cavity/liner coupling rather than heavy monolithic wall mass.

---

## International Literature & External Context

This proof-of-concept model builds upon established international research in locally resonant acoustic metamaterials, mass-law violation via negative effective dynamic mass, and transfer-matrix acoustic modeling (see `References.md` for citation policy and source details):

* AIAA Journal study on folded-core acoustic liners for low-frequency performance: https://arc.aiaa.org/doi/10.2514/1.J058017
* Journal of Applied Physics study on coupled-resonance sandwich acoustic metamaterials breaking the mass law: https://pubs.aip.org/aip/jap/article/136/21/213104/3323578/Broadband-low-frequency-sound-insulation-of-a
* ResearchGate record on ultra-thin bending labyrinth metasurfaces and sub-500 Hz noise reduction: https://www.researchgate.net/publication/386565423_Study_of_the_noise_reduction_performance_of_acoustic_enclosures_with_ultra-thin_bending_labyrinth_metasurfaces

---

## Repository Files

* `README.md` — Study summary, five-stage methodology, results, and hardware specifications.
* `CITATION.cff` — Citation metadata for Abhishek Singh and Google Gemini AI collaborative support.
* `References.md` — Intellectual property notice and controlled reference release policy.
* `src/sub500hz_trimodal_barrier_sim.py` — Stage 1 comparative benchmark simulation.
* `src/option3_stage1_stage2_optimizer.py` — Stage 2 constrained optimization and inverse dimension sizing script.
* `src/option3_stage3_acoustic_stl.py` — Stage 3 compact shell audit and one-third octave STL comparison.
* `src/option3_stage4_double_wall_cavity.py` — Stage 4 double-wall air cavity transfer-matrix model.
* `src/option3_stage5_lifecycle_stress_test.py` — Stage 5 10^9-cycle fatigue, thermal drift, shock, and felt-cavity stress test.
* `cad/option3_metamaterial_barrier.scad` — Parametric 3D OpenSCAD CAD model of the perimeter gasket and double-wall frame.

---

## Attribution & Collaboration

Copyright (c) 2026 Abhishek Singh. Developed as an independent research proof-of-concept simulation study with Google Gemini AI Support Collaboration.

---

## ⚡ Support

| Platform | Link |
| :--- | :--- |
| **PayPal** | [![PayPal](https://img.shields.io/badge/Donate-PayPal-blue.svg?logo=paypal)](https://www.paypal.me/Abhishek1033ubuntu) |
| **GitHub Sponsors** | [![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa.svg?logo=github)](https://github.com/sponsors/Abhishek1033ubuntu) |

