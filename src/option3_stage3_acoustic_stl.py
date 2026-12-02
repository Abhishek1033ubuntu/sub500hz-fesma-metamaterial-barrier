"""
Option 3 Stage 3 Verification:
Acoustic Sound Transmission Loss (STL) vs. Classical Acoustic Mass-Density Law
for Lightweight Aerospace & Precision Enclosure Barriers (20 - 500 Hz)

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
AI Collaborative Support: Google Gemini AI Support Collaboration
"""

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. ACOUSTIC & PANEL PARAMETERS (IDENTICAL 5.52 kg/m^2 AREAL MASS BUDGET)
# ==============================================================================
freqs = np.linspace(20.0, 500.0, 2000)
omega = 2.0 * np.pi * freqs

rho_0 = 1.21
c_0 = 343.0
Z_0 = rho_0 * c_0

A_panel = 0.25
m_panel = 1.20
m_added = 0.18
m_total = m_panel + m_added
m_areal = m_total / A_panel

# ==============================================================================
# 2. CLASSICAL ACOUSTIC MASS-DENSITY LAW (NORMAL & DIFFUSE FIELD)
# ==============================================================================
STL_mass_normal = 10.0 * np.log10(1.0 + ((omega * m_areal) / (2.0 * Z_0)) ** 2)
STL_mass_diffuse = np.maximum(STL_mass_normal - 5.0, 0.5)

# ==============================================================================
# 3. BASELINE RUBBER-MOUNTED PANEL STL
# ==============================================================================
k_rubber = 1.80e6 * (1.0 + 1j * 0.12)
Z_mech_base = (1j * omega * m_panel) + (k_rubber / (1j * omega))
Z_spec_base = Z_mech_base / A_panel
STL_baseline = 10.0 * np.log10(np.abs(1.0 + Z_spec_base / (2.0 * Z_0)) ** 2)

# ==============================================================================
# 4. OPTIMIZED OPTION 3 BARRIER (WITH COMPACT <16 mm CORE-SHELL FIX)
# ==============================================================================
k_mat_opt = 0.160e6
eta_mat_opt = 0.26

sma_freqs = np.array([47.8, 60.0, 85.7])
sma_masses = np.array([0.0910, 0.0319, 0.0337])
sma_etas = np.array([0.34, 0.31, 0.29])

Z_sma = np.zeros_like(omega, dtype=complex)
for f_r, m_r, eta_r in zip(sma_freqs, sma_masses, sma_etas):
    w_r = 2.0 * np.pi * f_r
    k_r = m_r * (w_r ** 2) * (1.0 + 1j * eta_r)
    Z_sma += (k_r * (-(omega ** 2) * m_r)) / (k_r - (omega ** 2) * m_r)

core_freqs = np.array([147.2, 190.5, 246.7, 319.5, 413.7])
core_masses = np.array([0.0047, 0.0048, 0.0046, 0.0046, 0.0047])
core_etas = np.array([0.20, 0.20, 0.19, 0.19, 0.18])

Z_meta = np.zeros_like(omega, dtype=complex)
for f_c, m_c, eta_c in zip(core_freqs, core_masses, core_etas):
    w_c = 2.0 * np.pi * f_c
    k_c = m_c * (w_c ** 2) * (1.0 + 1j * eta_c)
    Z_meta += (k_c * (-(omega ** 2) * m_c)) / (k_c - (omega ** 2) * m_c)

k_mat_c = k_mat_opt * (1.0 + 1j * eta_mat_opt)
k_eff_opt = k_mat_c + Z_sma + Z_meta

H_trans = k_mat_c / (k_eff_opt - (omega ** 2) * m_panel)
Z_spec_opt = (2.0 * Z_0) * ((1.0 / H_trans) - 1.0)
STL_opt3 = 10.0 * np.log10(np.abs(1.0 + Z_spec_opt / (2.0 * Z_0)) ** 2)

RHO_WC = 15630.0
G_FOAM_SHELL = 0.032e6
N_CORES = 12
print("=" * 78)
print("STAGE 3 COMPACT CORE-SHELL PACKAGING AUDIT (G_shell = 0.032 MPa)")
print("=" * 78)
for idx, (fc, ms) in enumerate(zip(core_freqs, core_masses)):
    m_sph = ms / N_CORES
    R_c = ((3.0 * m_sph) / (4.0 * np.pi * RHO_WC)) ** (1.0 / 3.0)
    k_req = m_sph * ((2.0 * np.pi * fc) ** 2)
    dr = (6.0 * np.pi * G_FOAM_SHELL * (R_c ** 2)) / k_req
    outer_d = (2.0 * R_c + 2.0 * dr) * 1000.0
    print(f"Stage {idx+1} ({fc:5.1f} Hz): Core D = {2*R_c*1000:.2f} mm | Shell t = {dr*1000:.2f} mm | Outer D = {outer_d:.2f} mm")

# ==============================================================================
# 5. ONE-THIRD OCTAVE BAND STL COMPARISON TABLE (25 Hz - 500 Hz)
# ==============================================================================
octave_centers = [25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500]

print("\n" + "=" * 78)
print(f"ONE-THIRD OCTAVE SOUND TRANSMISSION LOSS (STL) AT {m_areal:.2f} kg/m^2 AREAL MASS")
print("=" * 78)
print(f"{'Band (Hz)':<10} | {'Mass Law (dB)':>13} | {'Baseline (dB)':>13} | {'Option 3 (dB)':>13} | {'Gain vs Mass Law':>16}")
print("-" * 78)

for fc in octave_centers:
    f_lo = fc / (2.0 ** (1.0 / 6.0))
    f_hi = fc * (2.0 ** (1.0 / 6.0))
    mask = (freqs >= f_lo) & (freqs <= f_hi)
    if np.any(mask):
        stl_ml = -10.0 * np.log10(np.mean(10.0 ** (-STL_mass_normal[mask] / 10.0)))
        stl_bl = -10.0 * np.log10(np.mean(10.0 ** (-STL_baseline[mask] / 10.0)))
        stl_o3 = -10.0 * np.log10(np.mean(10.0 ** (-STL_opt3[mask] / 10.0)))
        gain = stl_o3 - stl_ml
        print(f"{fc:<10.1f} | {stl_ml:>13.2f} | {stl_bl:>13.2f} | {stl_o3:>13.2f} | {gain:>+15.2f} dB")
print("=" * 78)

# ==============================================================================
# 6. PLOT: STL CURVES & MASS-LAW VIOLATION ZONE
# ==============================================================================
plt.figure(figsize=(11, 6.0), dpi=300)

plt.plot(freqs, STL_mass_normal, color='#2c3e50', linestyle='--', linewidth=2.2,
         label=f'Classical Mass Law (Normal, {m_areal:.2f} kg/m^2)')
plt.plot(freqs, STL_mass_diffuse, color='#7f8c8d', linestyle=':', linewidth=1.8,
         label=f'Classical Mass Law (Diffuse Field, {m_areal:.2f} kg/m^2)')
plt.plot(freqs, STL_baseline, color='#c0392b', linestyle='-.', linewidth=2.0,
         label='Baseline Rubber-Mounted Panel (Dip @ 195 Hz)')
plt.plot(freqs, STL_opt3, color='#117a65', linewidth=2.8,
         label='Optimized Option 3 Barrier (Fe-SMA + Graded High-Z)')

plt.fill_between(freqs, STL_mass_normal, STL_opt3, where=(STL_opt3 > STL_mass_normal),
                 color='#16a085', alpha=0.22, label='Mass-Law Violation Zone (Superior Attenuation)')

plt.title('Stage 3 Acoustic Benchmark: Sub-500 Hz Sound Transmission Loss vs. Classical Mass Law',
          fontsize=12, fontweight='bold', pad=12)
plt.xlabel('Frequency (Hz)', fontsize=11, fontweight='bold')
plt.ylabel('Sound Transmission Loss, STL (dB)', fontsize=11, fontweight='bold')
plt.xlim(20, 500)
plt.ylim(0, 45)
plt.grid(True, which='both', linestyle='--', alpha=0.45)
plt.legend(loc='upper left', fontsize=9.0, frameon=True)

plt.tight_layout()
plt.savefig('option3_stage3_acoustic_stl.png', dpi=300)
plt.show()
