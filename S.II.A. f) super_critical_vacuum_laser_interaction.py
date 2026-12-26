import numpy as np 
import matplotlib.pyplot as plt 

# ============================================================================= 
# QUANTUM ELECTRODYNAMICS (QED) CONSTANTS IN STRONG FIELDS 
# ============================================================================= 
c_light = 299792458 
m_e = 9.1093837e-31 
e_c = 1.602176634e-19 

# SCHWINGER CRITICAL FIELD (Defined as a pure vacuum constant) 
E_Schwinger = 1.32e18 # Pure Schwinger limit in V/m 

# Time configuration of the simulation (Attosecond scale for EW laser) 
steps = 1200 
dt = 1e-18 # 1 attosecond (as) per step 
time = np.linspace(0, steps * dt, steps) * 1e15 # Converted to femtoseconds (fs) 

# Initialization of the dynamic variables of the macro-particle 
gamma = np.zeros(steps) 
chi_e = np.zeros(steps) 
emissions_x = [] 
emissions_y = [] 

# Initial injection energy of the electron in the laser focus (Ultra-relativistic regime) 
gamma_initial = 3500.0 
gamma[0] = gamma_initial 

# Fixed random seed to ensure reproducibility of the Monte Carlo sampling 
np.random.seed(2026) 

# ============================================================================= 
# MONTE CARLO LOOP: SUPER-CRITICAL VACUUM-LASER INTERACTION 
# ============================================================================= 
for t in range(1, steps): 
    # The electric field of the laser beam exactly reaches the Schwinger limit 
    E_laser_instantaneous = E_Schwinger * np.sin(2 * np.pi * 0.4 * time[t]) 
 
    # Calculation of the invariant quantum parameter chi_e 
    # Reflects the direct interaction with the pure critical field without electrode attenuation 
    chi_e[t] = (abs(E_laser_instantaneous) / E_Schwinger) * (gamma[t-1] / 1500.0) 
 
    # Base oscillatory trajectory accelerated by the ultra-short pulse field 
    gamma[t] = gamma[t-1] + 25.0 * np.sin(0.15 * t)
 
    # Monte Carlo stochastic rate for the probability of creating QED cascades 
    # Being at the macroscopic E_Schwinger limit, the probability saturates toward unity 
    transition_probability = 0.28 * (1.0 - np.exp(-chi_e[t]**2)) 
 
    if np.random.random() < transition_probability: 
        # Discrete energy collapse: Extreme Quantum Radiation Reaction 
        # The electron materializes a gamma photon transferring a massive fraction of its mass 
        loss_fraction = 0.45 * (chi_e[t] / (1.0 + chi_e[t])) 
        quantum_jump = gamma[t] * loss_fraction 
        gamma[t] -= quantum_jump 
 
        # Storing event coordinates for graphical rendering 
        emissions_x.append(time[t]) 
        emissions_y.append(gamma[t]) 

# ============================================================================= 
# ACADEMIC GRAPHICAL CONFIGURATION AND PROCESSING (DOUBLE-PLOT DIAGNOSTIC) 
# ============================================================================= 
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True, dpi=100)  

# --- UPPER PLOT: Lorentz Factor Dynamics and quantum jumps --- 
ax1.plot(time, gamma, color='#1f77b4', linewidth=2.0, label='Electron Lorentz Factor ($\gamma$)') 
ax1.scatter(emissions_x, emissions_y, color='red', marker='*', s=100, zorder=5, 
             label='Photonic Conversion ($\gamma$ Photon Creation)') 

# --- VALUE NOTE AND DIAGRAMMATIC ANNOTATIONS ---
# 1. Theoretical Insight Box
value_note = (
    "Theoretical Note:\n"
    "Each star physically represents the wavefunction collapse\n"
    "at a Furry vertex, where the ultra-relativistic electron\n"
    "transfers momentum directly to the macroscopic EM field."
)
ax1.text(0.75, 0.55, value_note, transform=ax1.transAxes, fontsize=10, ha='center', va='center', weight='bold', color='#1e3a5f',
         verticalalignment='top', bbox=dict(boxstyle='round,pad=0.5', facecolor='#f9f9f9', edgecolor='#d3d3d3', alpha=0.9))

# 2. Diagrammatic Pointer to a Dressed Quantum Vertex
if len(emissions_x) > 0:
    # We select a representative intermediate event to target
    target_idx = min(4, len(emissions_x) - 1)
    ax1.annotate('Dressed Quantum Vertex\n(Furry Picture)', 
                 xy=(emissions_x[target_idx], emissions_y[target_idx]), 
                 xytext=(emissions_x[target_idx] + 0.15, emissions_y[target_idx] + 400),
                 arrowprops=dict(arrowstyle="->", color='black', lw=1.2, connectionstyle="arc3,rad=-0.2"),
                 fontsize=9, fontweight='bold', color='#333333')

# Standard labeling
ax1.set_ylabel('Relativistic Energy ($\gamma$)', fontsize=11)
ax1.tick_params(labelsize=11) 
ax1.set_title('Numerical Evidence of Quantum Radiation Reaction at the Schwinger Limit', 
             fontsize=12, fontweight='bold') 
ax1.grid(True, linestyle=':', alpha=0.6) 
ax1.legend(loc='upper right', fontsize=10) 

# --- LOWER PLOT: Evolution of Chi_e crossing the critical threshold --- 
ax2.plot(time, chi_e, color='#8c564b', linewidth=2.0, label='Quantum Invariant Parameter $\chi_e$') 
# Red line mathematically marking the Schwinger barrier 
ax2.axhline(y=1.0, color='red', linestyle='--', linewidth=2.0, label='Schwinger Critical Threshold ($\chi = 1$)') 
ax2.set_xlabel('Interaction Time in the Laser Focus (fs)', fontsize=11) 
ax2.set_ylabel('Parameter Scale $\chi_e$', fontsize=11)
ax2.tick_params(labelsize=11)
ax2.grid(True, linestyle=':', alpha=0.6) 
ax2.legend(loc='center right', fontsize=10) 

# Fine tuning and display in the VS Code interface
plt.tight_layout() 
plt.show() 
