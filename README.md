# Inertia-Robust Governor Tuning for ISO 8528-5 Frequency Compliance of an Isolated Multi-Unit Diesel Power Plant in the Amazon

Diego Rol Melquiades, Júlio Daniel Libório Lima de Andrade and Israel Gondres Torné

This repository contains the simulation models, input data, and verification scripts supporting the manuscript submitted to *IEEE Latin America Transactions*.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24790241.svg)](https://doi.org/10.5281/zenodo.24790241)

## Manuscript Mapping (Tables and Figures)
- **Table I** (Load-flow cross-validation against Simscape Electrical): `code/lf_vs_simscape.py`
- **Table II** (24-h dispatch, fuel consumption, cost, and $\text{CO}_2$ emissions) & **Table III** ($N-1$ reserve verification): `code/steady_state.py`
- **Table IV** (Contingency event benchmarks C1–C6): `code/table_events.py` (using `code/corrected_events.py`)
- **Table V** (Inertia–dead-time–gain robustness and sensitivity verification): `code/tuning_map.py`, `code/deadtime_check.py`, `code/itae_benchmark2.py`, and `code/extra_analyses.py`
- **Table VI** (Three-phase EMT transient metrics): `code/rodar_sensibilidade_H.m`, `code/metricas_evento.m`, and `code/grafico_evento.m` (with `simulink/MascaraDigitalC52.slx` and `simulink/MascaraDigitalC62.slx`)
- **Figs. 3–5** (Load/dispatch profiles, compliance maps, and governor dynamic trajectories): `code/figures.py` and `code/fig_loop.py`
- **Fig. 6** (EMT vs. ROM frequency overlay for C5 and C6 at $H = 0.5\text{ s}$): `code/plot_emt_vs_rom.py`

## Repository Structure
- `code/`: Python and MATLAB scripts that reproduce all numerical tables, compliance maps, and figures in the manuscript:
  - `lf_vs_simscape.py` & `validate_vs_simscape.py`: Steady-state load-flow verification against Simscape Electrical (**Table I**).
  - `steady_state.py` & `corrected_events.py`: Radial load flow, 24-h block commitment, fuel consumption, cost, $\text{CO}_2$ emissions (**Table II**), $N-1$ contingency assessment (**Table III**), and corrected event parameters.
  - `table_events.py`: Generates the contingency benchmark metrics across Scenarios C1–C6 (**Table IV**).
  - `dynamics.py`: Reduced-order frequency model (ROM) with actuator rate limit, engine dead time ($T_d$), engine time constant ($T_m = 1.0\text{ s}$), and saturating PI governor.
  - `tuning_map.py`, `deadtime_check.py`, `itae_benchmark2.py` & `extra_analyses.py`: Inertia–dead-time–gain compliance maps and robustness verification across $H \in [0.5, 1.5]\text{ s}$ and $T_d \in [0, 100]\text{ ms}$ (**Table V**).
  - `fuel_curve_sensitivity.py` & `graphical_abstract.py`: Fuel-curve sensitivity check and graphical abstract generation.
  - `figures.py` & `fig_loop.py`: Generates the manuscript analytical figures (**Figs. 3–5**).
  - `plot_emt_vs_rom.py`: Overlays the three-phase EMT (Simulink) and reduced-order (ROM) frequency trajectories for Scenarios C5 and C6 at $H = 0.5\text{ s}$ (**Fig. 6**), using the 1 kHz reference trajectories `emt_C5_H05.csv` and `emt_C6_H05.csv`.
  - `rodar_sensibilidade_H.m`, `metricas_evento.m` & `grafico_evento.m`: MATLAB batch execution, transient event-metric extraction, and plotting scripts for three-phase EMT validation (**Table VI**).
  - `curva_carga_24h.csv` & `requirements.txt`: 24-hour normalized load profile and Python package dependencies.
- `simulink/`: MATLAB/Simulink (R2024b, Simscape Electrical) three-phase electromagnetic transient (EMT) models for Scenario C5 (`MascaraDigitalC52.slx`) and Scenario C6 (`MascaraDigitalC62.slx`), scenario parameter scripts (`dados_cenarios_C5.m`, `dados_cenarios_C6.m`), and setup instructions (`LEIAME_SIMULACAO_C5_C6.txt`).
- `data/`: 24-hour normalized load profile (`curva_carga_24h.csv`) scaled from the Apuí isolated power plant (Amazonas, Brazil).
- `docs/`: Single-line schematic diagrams of the simulated contingencies (`Circuito-Cenario-C5.pdf` and `Circuito-Cenario-C6.pdf`).

## Requirements
- Python 3.10+ (install dependencies via `pip install -r code/requirements.txt`).
- MATLAB / Simulink R2024b with Simscape Electrical (for `simulink/*.slx` and `code/*.m`), configured with the continuous variable-step stiff solver `ode23tb` ($\Delta t_{\max} = 100\,\mu\text{s}$, relative tolerance $10^{-4}$).

## Reproducing the Results
1. Python analytical tables and figures (**Tables I–V** and **Figs. 3–6**):
   ```bash
   cd code
   python lf_vs_simscape.py
   python steady_state.py
   python corrected_events.py
   python table_events.py
   python tuning_map.py
   python deadtime_check.py
   python itae_benchmark2.py
   python extra_analyses.py
   python figures.py
   python fig_loop.py
   python plot_emt_vs_rom.py emt_C5_H05.csv emt_C6_H05.csv
