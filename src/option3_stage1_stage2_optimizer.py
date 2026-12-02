"""
Option 3 Stage 1 & Stage 2 Optimization:
Multi-Alloy Fe-SMA Micro-Boundary Dampeners + Graded High-Z Metamaterial Gasket
Under a Strict <= 15% Added-Mass Budget (20 - 500 Hz)

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
AI Collaborative Support: Google Gemini AI Support Collaboration
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import differential_evolution

# ==============================================================================
# 1. SYSTEM & MASS BUDGET CONSTRAINTS
# ==============================================================================
freqs = np.linspace(20.0, 500.0, 2000)
omega = 2.0 * np.pi * freqs

m_panel = 1.20
MAX_MASS_RATIO = 0.15
M_BUDGET = m_panel * MAX_MASS_RATIO
F0 = 2.0

k_rubber = 1.80e6 * (1.0 + 1j * 0.12)
T_db_baseline = 20.0 * np.log10(np.abs((k_rubber * F0) / (k_rubber - (omega ** 2) * m_panel)) / F0)

def compute_option3_response(k_mat, eta_mat, sma_freqs, sma_masses, sma_etas, core_freqs, core_masses, core_etas):
    Z_sma = np.zeros_like(omega, dtype=complex)
    for f_r, m_r, eta_r in zip(sma_freqs, sma_masses, sma_etas):
        w_r = 2.0 * np.pi * f_r
        k_r = m_r * (w_r ** 2) * (1.0 + 1j * eta_r)
        Z_sma += (k_r * (-(omega ** 2) * m_r)) / (k_r - (omega ** 2) * m_r)

    Z_meta = np.zeros_like(omega, dtype=complex)
    for f_c, m_c, eta_c in zip(core_freqs, core_masses, core_etas):
        w_c = 2.0 * np.pi * f_c
        k_c = m_c * (w_c ** 2) * (1.0 + 1j * eta_c)
        Z_meta += (k_c * (-(omega ** 2) * m_c)) / (k_c - (omega ** 2) * m_c)

    k_mat_c = k_mat * (1.0 + 1j * eta_mat)
    k_eff = k_mat_c + Z_sma + Z_meta
    Z_dyn = k_eff - (omega ** 2) * m_panel
    X = F0 / Z_dyn
    F_trans = k_mat_c * X
    return 20.0 * np.log10(np.abs(F_trans) / F0)

T_db_unopt = compute_option3_response(
    k_mat=0.55e6, eta_mat=0.22,
    sma_freqs=[65.0, 135.0, 240.0], sma_masses=[0.09, 0.07, 0.05], sma_etas=[0.30, 0.28, 0.26],
    core_freqs=[190.0, 275.0, 360.0, 445.0], core_masses=[0.08, 0.06, 0.045, 0.035], core_etas=[0.16]*4
)

# ==============================================================================
# 2. STAGE 1 & 2 MULTI-OBJECTIVE OPTIMIZATION UNDER 15% MASS BUDGET
# ==============================================================================
SMA_ETAS = np.array([0.34, 0.31, 0.29])
CORE_ETAS = np.array([0.20, 0.20, 0.19, 0.19, 0.18])
ETA_MATRIX_OPT = 0.26

def unpack_params(params):
    k_mat = params[0]
    sma_f = np.sort(params[1:4])
    core_f = np.geomspace(params[7], params[8], 5)

    raw_weights = np.maximum(params[4:7].tolist() + params[9:14].tolist(), 1e-4)
    norm_masses = (raw_weights / np.sum(raw_weights)) * M_BUDGET

    sma_m = norm_masses[:3]
    core_m = norm_masses[3:]
    return k_mat, sma_f, sma_m, core_f, core_m

def objective(params):
    k_mat, sma_f, sma_m, core_f, core_m = unpack_params(params)
    T_db = compute_option3_response(
        k_mat, ETA_MATRIX_OPT, sma_f, sma_m, SMA_ETAS, core_f, core_m, CORE_ETAS
    )

    peak_db = np.max(T_db)
    avg_db = 10.0 * np.log10(np.mean(10.0 ** (T_db / 10.0)))
    mask_hi = freqs >= 120.0
    hi_avg_db = 10.0 * np.log10(np.mean(10.0 ** (T_db[mask_hi] / 10.0)))

    above_zero = freqs[T_db > 0.0]
    crossover_hz = above_zero[-1] if len(above_zero) > 0 else 20.0
    penalty = 0.0
    if peak_db > 5.0:
        penalty += 2.5 * (peak_db - 5.0) ** 2
    if crossover_hz > 75.0:
        penalty += 0.15 * (crossover_hz - 75.0) ** 2

    return 0.45 * peak_db + 0.35 * avg_db + 0.20 * hi_avg_db + penalty

bounds = [
    (0.16e6, 0.45e6),
    (38.0, 75.0),
    (60.0, 105.0),
    (85.0, 145.0),
    (0.10, 1.00),
    (0.10, 1.00),
    (0.10, 1.00),
    (125.0, 190.0),
    (360.0, 485.0),
    (0.05, 1.00),
    (0.05, 1.00),
    (0.05, 1.00),
    (0.05, 1.00),
    (0.05, 1.00),
]

print("Running Stage 1 & 2 Constrained Differential Evolution Optimization...")
result = differential_evolution(objective, bounds, seed=42, maxiter=220, popsize=14, polish=True)
k_mat_opt, sma_f_opt, sma_m_opt, core_f_opt, core_m_opt = unpack_params(result.x)

T_db_opt = compute_option3_response(
    k_mat_opt, ETA_MATRIX_OPT, sma_f_opt, sma_m_opt, SMA_ETAS, core_f_opt, core_m_opt, CORE_ETAS
)

# ==============================================================================
# 3. INVERSE PHYSICAL SIZING: Fe-SMA FLEXURES & HIGH-Z CORE-SHELL INCLUSIONS
# ==============================================================================
N_STRIPS = 8
sma_alloys = [
    {"name": "Alloy A: Fe-17Mn-5Si-10Cr-4Ni", "E": 155e9, "rho": 7450.0, "t_mm": 0.35, "w_mm": 4.0},
    {"name": "Alloy B: Fe-28Mn-6Si-5Cr",      "E": 168e9, "rho": 7380.0, "t_mm": 0.40, "w_mm": 4.5},
    {"name": "Alloy C: Fe-14Mn-6Si-9Cr-5Ni",  "E": 178e9, "rho": 7500.0, "t_mm": 0.45, "w_mm": 5.0},
]

sma_designs = []
for i, (f_target, m_band, alloy) in enumerate(zip(sma_f_opt, sma_m_opt, sma_alloys)):
    m_single = m_band / N_STRIPS
    w_target = 2.0 * np.pi * f_target
    k_single = m_single * (w_target ** 2)

    t_m = alloy["t_mm"] * 1e-3
    w_m = alloy["w_mm"] * 1e-3
    I_beam = (w_m * (t_m ** 3)) / 12.0
    L_m = ((12.0 * alloy["E"] * I_beam) / k_single) ** (1.0 / 3.0)
    sma_designs.append({
        "band": i + 1,
        "alloy": alloy["name"],
        "freq_hz": f_target,
        "total_mass_g": m_band * 1000.0,
        "L_mm": L_m * 1000.0,
        "w_mm": alloy["w_mm"],
        "t_mm": alloy["t_mm"],
        "tip_mass_g": m_single * 1000.0
    })

RHO_WC = 15630.0
G_SHELL = 0.085e6
N_CORES_PER_STAGE = 12

core_designs = []
for j, (f_c, m_stage) in enumerate(zip(core_f_opt, core_m_opt)):
    m_sphere = m_stage / N_CORES_PER_STAGE
    R_core = ((3.0 * m_sphere) / (4.0 * np.pi * RHO_WC)) ** (1.0 / 3.0)
    d_core_mm = 2.0 * R_core * 1000.0

    w_c = 2.0 * np.pi * f_c
    k_dipole_req = m_sphere * (w_c ** 2)
    dr_shell = (6.0 * np.pi * G_SHELL * (R_core ** 2)) / k_dipole_req
    core_designs.append({
        "stage": j + 1,
        "freq_hz": f_c,
        "stage_mass_g": m_stage * 1000.0,
        "d_core_mm": d_core_mm,
        "t_shell_mm": dr_shell * 1000.0,
        "outer_d_mm": d_core_mm + 2.0 * dr_shell * 1000.0
    })

# ==============================================================================
# 4. PRINT OPTIMIZATION & MANUFACTURING SPECIFICATION REPORT
# ==============================================================================
def avg_band(t_arr, f1, f2):
    m = (freqs >= f1) & (freqs <= f2)
    return 10.0 * np.log10(np.mean(10.0 ** (t_arr[m] / 10.0)))

crossover_unopt = freqs[T_db_unopt > 0.0][-1]
crossover_opt = freqs[T_db_opt > 0.0][-1]

print("\n" + "=" * 78)
print("OPTION 3 STAGE 1 & STAGE 2 OPTIMIZATION RESULTS (MASS BUDGET <= 15.0%)")
print("=" * 78)
print(f"Total Added Mass Used: {(np.sum(sma_m_opt) + np.sum(core_m_opt))*1000:.2f} g / {M_BUDGET*1000:.2f} g ({((np.sum(sma_m_opt)+np.sum(core_m_opt))/m_panel)*100:.2f}%)")
print(f"Optimized Matrix Stiffness: {k_mat_opt/1e6:.3f} MN/m (Down from 0.550 MN/m)")
print("-" * 78)
print(f"{'Metric':<38} | {'Baseline':>10} | {'Unopt Opt-3':>11} | {'Optimized Opt-3':>15}")
print("-" * 78)
print(f"{'Peak Transmissibility (dB)':<38} | {np.max(T_db_baseline):>10.2f} | {np.max(T_db_unopt):>11.2f} | {np.max(T_db_opt):>15.2f}")
print(f"{'0 dB Isolation Crossover (Hz)':<38} | {freqs[T_db_baseline>0][-1]:>10.1f} | {crossover_unopt:>11.1f} | {crossover_opt:>15.1f}")
print(f"{'20 - 500 Hz Power-Avg Transm. (dB)':<38} | {avg_band(T_db_baseline, 20, 500):>10.2f} | {avg_band(T_db_unopt, 20, 500):>11.2f} | {avg_band(T_db_opt, 20, 500):>15.2f}")
print(f"{'120 - 500 Hz Deep-Band Avg (dB)':<38} | {avg_band(T_db_baseline, 120, 500):>10.2f} | {avg_band(T_db_unopt, 120, 500):>11.2f} | {avg_band(T_db_opt, 120, 500):>15.2f}")
print(f"{'Attenuation @ 500 Hz (dB)':<38} | {T_db_baseline[-1]:>10.2f} | {T_db_unopt[-1]:>11.2f} | {T_db_opt[-1]:>15.2f}")

print("\n" + "-" * 78)
print(f"PHYSICAL DIMENSIONS A: MULTI-ALLOY Fe-SMA MICRO-BOUNDARY FLEXURES ({N_STRIPS} strips/band)")
print("-" * 78)
print(f"{'Band':<5} | {'Alloy Composition':<28} | {'Freq(Hz)':>8} | {'L (mm)':>7} | {'w (mm)':>6} | {'t (mm)':>6} | {'Mass(g)':>7}")
for d in sma_designs:
    print(f"{d['band']:<5} | {d['alloy']:<28} | {d['freq_hz']:>8.1f} | {d['L_mm']:>7.2f} | {d['w_mm']:>6.2f} | {d['t_mm']:>6.2f} | {d['total_mass_g']:>7.1f}")

print("\n" + "-" * 78)
print(f"PHYSICAL DIMENSIONS B: GRADED HIGH-Z TUNGSTEN-CARBIDE CORE-SHELLS ({N_CORES_PER_STAGE} cores/stage)")
print("-" * 78)
print(f"{'Stage':<5} | {'Target Freq (Hz)':>16} | {'Core D (mm)':>11} | {'Shell t (mm)':>12} | {'Outer D (mm)':>12} | {'Mass(g)':>7}")
for c in core_designs:
    print(f"{c['stage']:<5} | {c['freq_hz']:>16.1f} | {c['d_core_mm']:>11.2f} | {c['t_shell_mm']:>12.2f} | {c['outer_d_mm']:>12.2f} | {c['stage_mass_g']:>7.1f}")
print("=" * 78)

# ==============================================================================
# 5. COMPARATIVE VISUALIZATION
# ==============================================================================
plt.figure(figsize=(11, 5.8), dpi=300)
plt.axhline(0, color='black', linestyle=':', linewidth=1.1, label='0 dB Isolation Threshold (Unity)')
plt.axhspan(0, 22, color='#ffe6e6', alpha=0.35, label='Amplification Zone (> 0 dB)')
plt.axhspan(-55, 0, color='#e6f5ec', alpha=0.35, label='Attenuation / Isolation Zone (< 0 dB)')

plt.plot(freqs, T_db_baseline, color='#7f8c8d', linestyle='--', linewidth=1.9, label='Baseline Homogeneous Rubber Gasket')
plt.plot(freqs, T_db_unopt, color='#d35400', linestyle='-.', linewidth=2.0, label='Unoptimized Option 3 (Initial Guess)')
plt.plot(freqs, T_db_opt, color='#117a65', linewidth=2.8, label='Optimized Option 3 (Stage 1 & 2, <=15% Mass)')

for f_s in sma_f_opt:
    plt.axvline(f_s, color='#2e86c1', linestyle=':', alpha=0.55, linewidth=1.0)
for f_c in core_f_opt:
    plt.axvline(f_c, color='#8e44ad', linestyle=':', alpha=0.45, linewidth=1.0)

plt.title('Option 3 Stage 1 & 2 Optimization: Mode-Locked Fe-SMA + Graded High-Z Metamaterial Gasket', fontsize=12, fontweight='bold', pad=12)
plt.xlabel('Excitation Frequency (Hz)', fontsize=11, fontweight='bold')
plt.ylabel('Transmissibility 20*log10|F_trans/F0| (dB)', fontsize=11, fontweight='bold')
plt.xlim(20, 500)
plt.ylim(-50, 22)
plt.grid(True, which='both', linestyle='--', alpha=0.45)
plt.legend(loc='upper right', fontsize=9.0, frameon=True, ncol=2)

plt.tight_layout()
plt.savefig('option3_stage1_stage2_optimized.png', dpi=300)
plt.show()
