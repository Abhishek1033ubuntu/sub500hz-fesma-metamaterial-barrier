"""
Option 3 Stage 5 Verification:
Full-Lifecycle Multi-Cycle Wear-Off (10^9 Cycles), Thermal Drift (-55C to +120C),
Shock Containment, and Felt-Damped Cavity Stabilization

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
AI Collaborative Support: Google Gemini AI Support Collaboration
"""

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. FREQUENCY GRID & LIFECYCLE OPERATING ENVELOPE
# ==============================================================================
freqs = np.linspace(20.0, 500.0, 2000)
omega = 2.0 * np.pi * freqs

rho_0 = 1.21
c_0 = 343.0
Z_0 = rho_0 * c_0
A_panel = 0.25
m_panel = 1.20
m_added = 0.18
m_liner = 0.35
d_gap = 0.020
m_combined_areal = (m_panel + m_added + m_liner) / A_panel

F_vibe_peak = 6.5

# ==============================================================================
# 2. COMPONENT-LEVEL FATIGUE & SHOCK STRESS AUDIT
# ==============================================================================
sma_specs = [
    {"name": "Band 1 (Fe-17Mn-5Si-10Cr-4Ni)", "f0": 47.8, "L": 0.02960, "w": 0.0040, "t": 0.00035, "E": 155e9, "m_tot": 0.0910, "eta0": 0.34},
    {"name": "Band 2 (Fe-28Mn-6Si-5Cr)",     "f0": 60.0, "L": 0.04401, "w": 0.0045, "t": 0.00040, "E": 168e9, "m_tot": 0.0319, "eta0": 0.31},
    {"name": "Band 3 (Fe-14Mn-6Si-9Cr-5Ni)", "f0": 85.7, "L": 0.04050, "w": 0.0050, "t": 0.00045, "E": 178e9, "m_tot": 0.0337, "eta0": 0.29},
]
N_STRIPS = 8
SIGMA_ENDURANCE_SMA = 320.0e6

print("=" * 84)
print("STAGE 5A: COMPONENT FATIGUE & 15g SHOCK CONTAINMENT STRESS AUDIT")
print("=" * 84)
for s in sma_specs:
    m_single = s["m_tot"] / N_STRIPS
    w_r = 2.0 * np.pi * s["f0"]
    k_single = m_single * (w_r ** 2)
    F_strip = (F_vibe_peak / 24.0) / s["eta0"]
    delta_peak = F_strip / k_single
    sigma_max = (3.0 * s["E"] * s["t"] * delta_peak) / (s["L"] ** 2)
    safety_factor = SIGMA_ENDURANCE_SMA / sigma_max
    gap_snubber_mm = ((0.65 * 550e6 * (s["L"] ** 2)) / (3.0 * s["E"] * s["t"])) * 1000.0
    print(f"{s['name']:<30} | Cyclic Stress: {sigma_max/1e6:6.1f} MPa | Fatigue SF: {safety_factor:4.2f}x | Snubber Gap: {gap_snubber_mm:4.2f} mm")

core_specs = [
    {"stage": 1, "f0": 147.2, "d_c": 0.00363, "t_s": 0.00593, "m_tot": 0.0047, "eta0": 0.20},
    {"stage": 2, "f0": 190.5, "d_c": 0.00366, "t_s": 0.00352, "m_tot": 0.0048, "eta0": 0.20},
    {"stage": 3, "f0": 246.7, "d_c": 0.00360, "t_s": 0.00213, "m_tot": 0.0046, "eta0": 0.19},
    {"stage": 4, "f0": 319.5, "d_c": 0.00360, "t_s": 0.00127, "m_tot": 0.0046, "eta0": 0.19},
    {"stage": 5, "f0": 413.7, "d_c": 0.00363, "t_s": 0.00075, "m_tot": 0.0047, "eta0": 0.18},
]
N_CORES = 12

print("-" * 84)
for c in core_specs:
    w_c = 2.0 * np.pi * c["f0"]
    x_cyc = (1.5 * 9.81) / (c["eta0"] * (w_c ** 2))
    gamma_cyc = x_cyc / c["t_s"]
    x_shock = (15.0 * 9.81) / (w_c ** 2)
    gamma_shock = x_shock / c["t_s"]
    print(f"Core-Shell Stage {c['stage']} ({c['f0']:5.1f} Hz)  | Cyclic Shear: {gamma_cyc*100:5.2f}% | 15g Shock Shear: {gamma_shock*100:6.2f}% (Limit: 280%)")
print("=" * 84)

# ==============================================================================
# 3. FULL-LIFECYCLE WEAR-OFF MODEL (N = 1 -> 10^9 CYCLES + THERMAL AGING)
# ==============================================================================
def compute_stage4_damped_stl(cycle_count, temp_c=20.0, R_cav=1500.0):
    log_n = np.log10(max(cycle_count, 1.0))
    wear_frac = np.clip(log_n / 9.0, 0.0, 1.0)

    thermal_shift = 1.0 - 0.0014 * (temp_c - 20.0)
    mat_drift = (1.0 - 0.06 * np.sqrt(wear_frac) + 0.14 * (wear_frac ** 1.5)) * thermal_shift
    k_mat = 0.160e6 * mat_drift
    eta_mat = 0.26 * (1.0 - 0.12 * wear_frac)

    Z_sma = np.zeros_like(omega, dtype=complex)
    for s in sma_specs:
        f_aged = s["f0"] * (1.0 - 0.045 * wear_frac) * np.sqrt(thermal_shift)
        eta_aged = s["eta0"] * (1.0 - 0.15 * wear_frac)
        w_r = 2.0 * np.pi * f_aged
        k_r = s["m_tot"] * (w_r ** 2) * (1.0 + 1j * eta_aged)
        Z_sma += (k_r * (-(omega ** 2) * s["m_tot"])) / (k_r - (omega ** 2) * s["m_tot"])

    Z_meta = np.zeros_like(omega, dtype=complex)
    for c in core_specs:
        f_c_aged = c["f0"] * (1.0 + 0.08 * wear_frac) * np.sqrt(thermal_shift)
        eta_c_aged = c["eta0"] * (1.0 - 0.10 * wear_frac)
        w_c = 2.0 * np.pi * f_c_aged
        k_c = c["m_tot"] * (w_c ** 2) * (1.0 + 1j * eta_c_aged)
        Z_meta += (k_c * (-(omega ** 2) * c["m_tot"])) / (k_c - (omega ** 2) * c["m_tot"])

    k_mat_c = k_mat * (1.0 + 1j * eta_mat)
    k_eff = k_mat_c + Z_sma + Z_meta
    H_trans_1 = k_mat_c / (k_eff - (omega ** 2) * m_panel)
    Z_spec_wall1 = (2.0 * Z_0) * ((1.0 / H_trans_1) - 1.0)

    Z_cavity = R_cav - 1j * ((rho_0 * (c_0 ** 2)) / (omega * d_gap))
    Z_liner = 1j * omega * (m_liner / A_panel) * (1.0 + 1j * 0.08)

    T11, T12 = np.ones_like(omega, dtype=complex), Z_spec_wall1
    T21, T22 = np.zeros_like(omega, dtype=complex), np.ones_like(omega, dtype=complex)

    Y_cav = 1.0 / Z_cavity
    T11, T21 = T11 + T12 * Y_cav, T21 + T22 * Y_cav
    T12, T22 = T11 * Z_liner + T12, T21 * Z_liner + T22

    denom = T11 * Z_0 + T12 + T21 * (Z_0 ** 2) + T22 * Z_0
    tau_p = (2.0 * Z_0) / denom
    return -10.0 * np.log10(np.abs(tau_p) ** 2)

STL_mass_law = 10.0 * np.log10(1.0 + ((omega * m_combined_areal) / (2.0 * Z_0)) ** 2)
STL_BOL = compute_stage4_damped_stl(1e3, temp_c=20.0, R_cav=1500.0)
STL_MID = compute_stage4_damped_stl(1e7, temp_c=65.0, R_cav=1500.0)
STL_EOL = compute_stage4_damped_stl(1e9, temp_c=120.0, R_cav=1500.0)
STL_COLD = compute_stage4_damped_stl(5e8, temp_c=-55.0, R_cav=1500.0)

# ==============================================================================
# 4. LIFECYCLE DRIFT REPORT TABLE
# ==============================================================================
print("\n" + "=" * 84)
print("STAGE 5B: FULL-LIFECYCLE ACOUSTIC STL RETENTION & CAVITY DIP FIX (R_cav=1500)")
print("=" * 84)
print(f"{'Freq (Hz)':<10} | {'Mass Law':>9} | {'BOL (10^3)':>11} | {'EOL (10^9)':>11} | {'Cold (-55C)':>11} | {'Max Drift':>10}")
print("-" * 84)
for fc in [40, 63, 100, 160, 250, 360, 400, 500]:
    idx = np.argmin(np.abs(freqs - fc))
    ml = STL_mass_law[idx]
    bol = STL_BOL[idx]
    eol = STL_EOL[idx]
    cold = STL_COLD[idx]
    drift = eol - bol
    print(f"{fc:<10.1f} | {ml:>9.2f} | {bol:>11.2f} | {eol:>11.2f} | {cold:>11.2f} | {drift:>+9.2f} dB")
print("=" * 84)

# ==============================================================================
# 5. PLOT: FULL-LIFECYCLE ENVELOPE (BOL vs. 10^9 CYCLES vs. -55 C)
# ==============================================================================
plt.figure(figsize=(11, 6.0), dpi=300)

plt.plot(freqs, STL_mass_law, color='#2c3e50', linestyle='--', linewidth=2.0,
         label='Classical Mass Law (6.92 kg/m^2)')
plt.plot(freqs, STL_BOL, color='#0e6655', linewidth=2.6,
         label='Beginning of Life (BOL: 10^3 cycles, 20 C, Felt-Damped Cavity)')
plt.plot(freqs, STL_MID, color='#2980b9', linestyle='-.', linewidth=2.0,
         label='Mid-Life Operational (10^7 cycles, 65 C)')
plt.plot(freqs, STL_EOL, color='#c0392b', linewidth=2.2,
         label='End of Life (EOL: 10^9 cycles, 120 C Aged)')
plt.plot(freqs, STL_COLD, color='#7d3c98', linestyle=':', linewidth=2.0,
         label='Arctic/Altitude Cold Soak (5x10^8 cycles, -55 C)')

plt.fill_between(freqs, STL_EOL, STL_BOL, color='#16a085', alpha=0.16,
                 label='Full-Lifecycle Performance Envelope')

plt.title('Stage 5 Stress Test: 10^9-Cycle Fatigue, Thermal Drift (-55 C to +120 C) & Cavity Stabilization',
          fontsize=11.5, fontweight='bold', pad=12)
plt.xlabel('Frequency (Hz)', fontsize=11, fontweight='bold')
plt.ylabel('Sound Transmission Loss, STL (dB)', fontsize=11, fontweight='bold')
plt.xlim(20, 500)
plt.ylim(-5, 50)
plt.grid(True, which='both', linestyle='--', alpha=0.45)
plt.legend(loc='upper left', fontsize=8.5, frameon=True)

plt.tight_layout()
plt.savefig('option3_stage5_lifecycle_stress_test.png', dpi=300)
plt.show()
