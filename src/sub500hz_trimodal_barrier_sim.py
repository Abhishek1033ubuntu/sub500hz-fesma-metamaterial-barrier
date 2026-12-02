"""
Sub-500 Hz Broadband Acoustic & Vibration Transmission Simulation
Comparing:
  1. Baseline Homogeneous Rubber Gasket
  2. Standalone Calculated-Width Flextensional Piezo-Shunt Layer
  3. Multi-Alloy Fe-SMA + Graded Heavy-Core Metamaterial Gasket
  4. Integrated Tri-Modal Hybrid Barrier

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
AI Collaborative Support: Google Gemini AI Support Collaboration
"""

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# 1. GLOBAL EXCITATION & LIGHTWEIGHT STRUCTURE PARAMETERS (20 - 500 Hz)
# ==============================================================================
freqs = np.linspace(20.0, 500.0, 2000)       # Frequency sweep (Hz)
omega = 2.0 * np.pi * freqs                  # Angular frequency (rad/s)

m_panel = 1.20                               # Effective modal mass of lightweight barrier (kg)
F0 = 2.0                                     # Harmonic excitation force amplitude (N)

# ==============================================================================
# 2. CASE 1: BASELINE RUBBER GASKET (EPDM / SILICONE)
# ==============================================================================
k_rubber = 1.80e6                            # Effective compressive/shear stiffness (N/m)
eta_rubber = 0.12                            # Viscoelastic loss factor
k_rubber_complex = k_rubber * (1.0 + 1j * eta_rubber)

Z_dyn_1 = k_rubber_complex - (omega ** 2) * m_panel
X_1 = F0 / Z_dyn_1
F_trans_1 = k_rubber_complex * X_1
T_db_1 = 20.0 * np.log10(np.abs(F_trans_1) / F0)

# ==============================================================================
# 3. CASE 2: STANDALONE CALCULATED-WIDTH PIEZO-SHUNT LAYER (FLEXTENSIONAL PZT-5H)
# ==============================================================================
w_piezo = 0.0185                             # Calculated substrate width: 18.5 mm
L_piezo = 0.0420                             # Active beam span: 42.0 mm
t_piezo = 0.00045                            # Substrate thickness: 0.45 mm
n_elements = 6                               # Parallel flextensional strips per mount

E_p = 62.0e9                                 # Young's modulus (Pa)
d31 = -274e-12                               # Piezoelectric strain constant (C/N)
eps33_T = 3400 * 8.854e-12                   # Permittivity at constant stress (F/m)
k31_sq = (d31 ** 2) * E_p / eps33_T
eps33_S = eps33_T * (1.0 - k31_sq)
eta_piezo_mech = 0.03

alpha_lever = 4.5
I_area = (w_piezo * (t_piezo ** 3)) / 12.0
k_beam_single = (12.0 * E_p * I_area) / (L_piezo ** 3)
k_piezo_sc = n_elements * k_beam_single * (alpha_lever ** 2)

Cp = n_elements * (eps33_S * w_piezo * L_piezo) / t_piezo
Theta = n_elements * alpha_lever * (3.0 * E_p * d31 * w_piezo * t_piezo) / (2.0 * L_piezo)

f_tune_shunt = 165.0
omega_tune = 2.0 * np.pi * f_tune_shunt
L_syn = 1.0 / ((omega_tune ** 2) * Cp)
R_load = 4200.0

Z_shunt = R_load + 1j * omega * L_syn
Y_elec = (1j * omega * Cp) + (1.0 / Z_shunt)

k_piezo_elec = (1j * omega * (Theta ** 2)) / Y_elec
k_piezo_total = k_piezo_sc * (1.0 + 1j * eta_piezo_mech) + k_piezo_elec

Z_dyn_2 = k_piezo_total - (omega ** 2) * m_panel
X_2 = F0 / Z_dyn_2
V_piezo_2 = (1j * omega * Theta * X_2) / Y_elec
I_load_2 = V_piezo_2 / Z_shunt
P_harvest_2_uW = 0.5 * (np.abs(I_load_2) ** 2) * R_load * 1e6

F_trans_2 = k_piezo_total * X_2
T_db_2 = 20.0 * np.log10(np.abs(F_trans_2) / F0)

# ==============================================================================
# 4. CASE 3: MULTI-ALLOY Fe-SMA + GRADED HEAVY-CORE METAMATERIAL GASKET
# ==============================================================================
k_matrix = 0.55e6
eta_matrix = 0.22

sma_freqs = np.array([65.0, 135.0, 240.0])
sma_masses = np.array([0.09, 0.07, 0.05])
sma_etas = np.array([0.30, 0.28, 0.26])

Z_sma_total = np.zeros_like(omega, dtype=complex)
for f_r, m_r, eta_r in zip(sma_freqs, sma_masses, sma_etas):
    w_r = 2.0 * np.pi * f_r
    k_r = m_r * (w_r ** 2) * (1.0 + 1j * eta_r)
    Z_sma_total += (k_r * (-(omega ** 2) * m_r)) / (k_r - (omega ** 2) * m_r)

core_freqs = np.array([190.0, 275.0, 360.0, 445.0])
core_masses = np.array([0.08, 0.06, 0.045, 0.035])
core_etas = np.array([0.16, 0.16, 0.15, 0.15])

Z_meta_total = np.zeros_like(omega, dtype=complex)
for f_c, m_c, eta_c in zip(core_freqs, core_masses, core_etas):
    w_c = 2.0 * np.pi * f_c
    k_c = m_c * (w_c ** 2) * (1.0 + 1j * eta_c)
    Z_meta_total += (k_c * (-(omega ** 2) * m_c)) / (k_c - (omega ** 2) * m_c)

k_case3_eff = k_matrix * (1.0 + 1j * eta_matrix) + Z_sma_total + Z_meta_total
Z_dyn_3 = k_case3_eff - (omega ** 2) * m_panel
X_3 = F0 / Z_dyn_3
F_trans_3 = (k_matrix * (1.0 + 1j * eta_matrix)) * X_3
T_db_3 = 20.0 * np.log10(np.abs(F_trans_3) / F0)

# ==============================================================================
# 5. CASE 4: INTEGRATED TRI-MODAL HYBRID BARRIER
# ==============================================================================
w_piezo_4 = 0.0210
I_area_4 = (w_piezo_4 * (t_piezo ** 3)) / 12.0
k_piezo_sc_4 = n_elements * ((12.0 * E_p * I_area_4) / (L_piezo ** 3)) * (alpha_lever ** 2)
Cp_4 = n_elements * (eps33_S * w_piezo_4 * L_piezo) / t_piezo
Theta_4 = n_elements * alpha_lever * (3.0 * E_p * d31 * w_piezo_4 * t_piezo) / (2.0 * L_piezo)

L_syn_4 = 1.0 / (((2.0 * np.pi * 210.0) ** 2) * Cp_4)
Z_shunt_4 = R_load + 1j * omega * L_syn_4
Y_elec_4 = (1j * omega * Cp_4) + (1.0 / Z_shunt_4)
k_piezo_4 = k_piezo_sc_4 * (1.0 + 1j * eta_piezo_mech) + (1j * omega * (Theta_4 ** 2)) / Y_elec_4

k_stage2 = k_matrix * (1.0 + 1j * eta_matrix) + Z_sma_total + Z_meta_total
k_series_4 = (k_piezo_4 * k_stage2) / (k_piezo_4 + k_stage2)

Z_dyn_4 = k_series_4 - (omega ** 2) * m_panel
X_4 = F0 / Z_dyn_4

F_trans_4 = k_series_4 * X_4
X_piezo_rel_4 = F_trans_4 / k_piezo_4
V_piezo_4 = (1j * omega * Theta_4 * X_piezo_rel_4) / Y_elec_4
I_load_4 = V_piezo_4 / Z_shunt_4
P_harvest_4_uW = 0.5 * (np.abs(I_load_4) ** 2) * R_load * 1e6

T_db_4 = 20.0 * np.log10(np.abs(F_trans_4) / F0)

# ==============================================================================
# 6. PERFORMANCE SUMMARY METRICS
# ==============================================================================
def band_avg_db(t_db, f_low, f_high):
    mask = (freqs >= f_low) & (freqs <= f_high)
    linear_power = 10.0 ** (t_db[mask] / 10.0)
    return 10.0 * np.log10(np.mean(linear_power))

print("=" * 72)
print("SUB-500 Hz BARRIER COMPARATIVE SIMULATION RESULTS (20 - 500 Hz)")
print("=" * 72)
print(f"Calculated Piezo Strip Width (Case 2 / Case 4): {w_piezo*1000:.1f} mm / {w_piezo_4*1000:.1f} mm")
print(f"Internal Piezo Capacitance Cp: {Cp*1e9:.2f} nF | Synthetic Inductance: {L_syn:.2f} H")
print("-" * 72)
print(f"{'Architecture':<42} | {'Peak (dB)':>9} | {'20-500Hz Avg':>12}")
print("-" * 72)
print(f"{'1. Baseline Rubber Gasket':<42} | {np.max(T_db_1):>9.2f} | {band_avg_db(T_db_1, 20, 500):>12.2f}")
print(f"{'2. Standalone Piezo-Shunt Layer':<42} | {np.max(T_db_2):>9.2f} | {band_avg_db(T_db_2, 20, 500):>12.2f}")
print(f"{'3. Multi-Alloy Fe-SMA + Metamaterial':<4
