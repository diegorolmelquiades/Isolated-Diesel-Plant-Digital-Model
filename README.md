# G-meo-Digital: Simulation-Based Digital Model of an Isolated Multi-Unit Diesel Power Plant

This repository contains the simulation models, input data, and analysis scripts supporting the paper:

> **Inertia-Robust Governor Tuning for ISO 8528-5 Frequency Compliance of an Isolated Multi-Unit Diesel Power Plant in the Amazon**  
> Diego Rol Melquiades, Júlio Daniel Libório Lima de Andrade, Edmundo Alves Neto, Filiphe Marques Cruz, and Israel Gondres Torné

## Repository Structure

- **`code/`**: Python and MATLAB scripts that reproduce all numerical tables and figures in the manuscript:
  - Steady-state radial load flow, block commitment, fuel consumption, cost, and $\text{CO}_2$ emissions (**Tables I, III, IV** and **Fig. 3**).
  - Reduced-order frequency model (ROM), corrected contingency benchmarks, and inertia–dead-time–gain compliance maps (**Tables II, V** and **Figs. 4, 5**).
  - MATLAB initialization and event-metric scripts for three-phase EMT validation (**Table VI**).
- **`simulink/`**: MATLAB/Simulink (R2024b, Simscape Electrical) three-phase electromagnetic transient (EMT) models for Scenario C5 (`MascaraDigitalC52.slx`) and Scenario C6 (`MascaraDigitalC6.slx`).
- **`data/`**: 24-hour normalized load profile and plant equipment parameters scaled from the Apuí isolated power plant (Amazonas, Brazil).

## Requirements

- **Python 3.10+** with `numpy`, `scipy`, `pandas`, and `matplotlib` (for `code/*.py`).
- **MATLAB / Simulink R2024b** with **Simscape Electrical** (for `simulink/*.slx` and `code/*.m`), configured with the continuous variable-step stiff solver `ode23tb` ($\Delta t_{\max} = 100\,\mu\text{s}$, relative tolerance $10^{-4}$).

## Reproducing the Results

1. **Python scripts (Tables I–V and Figs. 3–5):**
   ```bash
   cd code
   python load_flow.py
   python rom_simulation.py
   python compliance_map.py
   python plot_figures.py