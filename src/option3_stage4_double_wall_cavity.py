"""
Option 3 Stage 4 Sequential Verification:
Double-Wall Air Cavity (20 mm) + Lightweight Liner Coupled to Optimized Option 3
Across 20 - 500 Hz Airborne Sound Transmission Loss (STL)

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
AI Collaborative Support: Google Gemini AI Support Collaboration
"""

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. ACOUSTIC & GEOMETRIC PARAMETERS (20 - 500 Hz)
# ==============================================================================
freqs = np.linspace(20.0, 500.0, 2000)
omega = 2.0 * np.pi * freqs

rho_0 = 1.21
c_0 = 343.0
Z_0 = rho_0 * c_0

A_panel = 0.25
m_panel = 1.20
m_added = 0.18
m_outer_total = m_panel + m_added

d_gap = 0.020
m_liner = 0.35
eta_liner = 0.08
m_combined_areal = (m_outer_total + m_liner) / A_panel

# ==============================================================================
# 2. CLASSICAL MASS LAW & STAGE 3 SINGLE-WALL OPTION 3 REFERENCE
# ==============================================================================
STL_mass_combined = 10.0 * np.log10(1.0 + ((omega * m_combined_areal) / (2.0 * Z_0)) ** 2)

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
H_trans_1 = k_mat_c / (k_eff_opt - (omega ** 2) * m_panel)
Z_spec_wall1 = (2.0 * Z_0) * ((1.0 / H_trans_1) - 1.0)
STL_stage3_single = 10.0 * np.log10(np.abs(1.0 + Z_spec_wall1 / (2.0 * Z_0)) ** 2)

# ==============================================================================
# 3. STAGE 4: DOUBLE-WALL CAVITY (20 mm) + LIGHTWEIGHT LINER MODEL
# ==============================================================================
R_cav = 45.0 * (d_gap / 0.020)
Z_cavity = R_cav - 1j * ((rho_0 * (c_0 ** 2)) / (omega * d_gap))
Z_liner = 1j * omega * (m_liner / A_panel) * (1.0 + 1j * eta_liner)

T11 = np.ones_like(omega, dtype=complex)
T12 = Z_spec_wall1
T21 = np.zeros_like(omega, dtype=complex)
T22 = np.ones_like(omega, dtype=complex)

def apply_series_impedance(a11, a12, a21, a22, z_s):
    return a11, a11 * z_s + a12, a21, a21 * z_s + a22

def apply_shunt_admittance(a11, a12, a21, a22, y_p):
    return a11 + a12 * y_p, a12, a21 + a22 * y_p, a22

T11, T12, T21, T22 = apply_series_impedance(T11, T12, T21, T22, Z_spec_wall1)
T11, T12, T21, T22 = apply_shunt_admittance(T11, T12, T21, T22, 1.0 / Z_cavity)
T11, T12, T21, T22 = apply_series_impedance(T11, T12, T21, T22, Z_liner)

denom = T11 * Z_0 + T12 + T21 * (Z_0 ** 2) + T22 * Z_0
tau_p = (2.0 * Z_0) / denom
STL_stage4_dw = -10.0 * np.log10(np.abs(tau_p) ** 2)

f_mam = (1.0 / (2.0 * np.pi)) * np.sqrt(
    ((rho_0 * (c_0 ** 2)) / d_gap) * ((1.0 / (m_outer_total / A_panel)) + (1.0 / (m_liner / A_panel)))
)

# ==============================================================================
# 4. SUMMARY TABLE ACROSS SUB-100 Hz AND BROADBAND SUB-500 Hz
# ==============================================================================
check_freqs = [25, 40, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500]
print("=" * 82)
print("STAGE 4 DOUBLE-WALL CAVITY (20 mm) + LINER EVALUATION (20 - 500 Hz)")
print("=" * 82)
print(f"Estimated Mass-Air-Mass Resonance f_mam: {f_mam:.1f} Hz | Combined Areal Mass: {m_combined_areal:.2f} kg/m^2")
print("-" * 82)
print(f"{'Freq (Hz)':<10} | {'Mass Law (dB)':>13} | {'Stage 3 1-Wall':>14} | {'Stage 4 2-Wall':>14} | {'2-Wall Gain':>12}")
print("-" * 82)

for fc in check_freqs:
    idx = np.argmin(np.abs(freqs - fc))
    ml = STL_mass_combined[idx]
    s3 = STL_stage3_single[idx]
    s4 = STL_stage4_dw[idx]
    gain = s4 - s3
    print(f"{fc:<10.1f} | {ml:>13.2f} | {s3:>14.2f} | {s4:>14.2f} | {gain:>+11.2f} dB")
print("=" * 82)

# ==============================================================================
# 5. PLOT: STAGE 4 DOUBLE-WALL STL COMPARISON
# ==============================================================================
plt.figure(figsize=(11, 5.8), dpi=300)

plt.plot(freqs, STL_mass_combined, color='#2c3e50', linestyle='--', linewidth=2.0,
         label=f'Classical Mass Law ({m_combined_areal:.2f} kg/m^2)')
plt.plot(freqs, STL_stage3_single, color='#d35400', linestyle='-.', linewidth=2.0,
         label='Stage 3: Single-Wall Option 3 (5.52 kg/m^2)')
plt.plot(freqs, STL_stage4_dw, color='#0e6655', linewidth=2.8,
         label='Stage 4: Option 3 + 20 mm Air Cavity + Light Liner')

plt.axvline(f_mam, color='#7d3c98', linestyle=':', linewidth=1.3,
            label=f'Mass-Air-Mass Resonance (~{f_mam:.0f} Hz)')

plt.title('Stage 4 Sequential Check: 20 mm Double-Wall Air Cavity Effect on Option 3 STL',
          fontsize=12, fontweight='bold', pad=12)
plt.xlabel('Frequency (Hz)', fontsize=11, fontweight='bold')
plt.ylabel('Sound Transmission Loss, STL (dB)', fontsize=11, fontweight='bold')
plt.xlim(20, 500)
plt.ylim(-10, 55)
plt.grid(True, which='both', linestyle='--', alpha=0.45)
plt.legend(loc='upper left', fontsize=8.8, frameon=True)

plt.tight_layout()
plt.savefig('option3_stage4_double_wall_stl.png', dpi=300)
plt.show()
