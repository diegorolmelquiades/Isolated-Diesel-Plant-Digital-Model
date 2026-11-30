# G-meo-Digital: Simulation-Based Digital Model of an Isolated Multi-Unit Diesel Power Plant

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24698293.svg)](https://doi.org/10.5281/zenodo.24698293)

This repository contains the simulation models, input data, and verification scripts supporting the paper:

> **Inertia-Robust Governor Tuning for ISO 8528-5 Frequency Compliance of an Isolated Multi-Unit Diesel Power Plant in the Amazon**  
> Diego Rol Melquiades, Júlio Daniel Libório Lima de Andrade, Edmundo Alves Neto, Filiphe Marques Cruz, and Israel Gondres Torné

## Repository Structure

- **`code/`**: Python and MATLAB scripts that reproduce all numerical tables and figures in the manuscript:
  - `load_flow_and_dispatch.py`: Steady-state radial load flow, block commitment, fuel consumption, cost, and $\text{CO}_2$ emissions (**Tables I, III, IV** and **Fig. 3**).
  - `rom_and_compliance.py`: Reduced-order frequency model (ROM), corrected contingency benchmarks, and inertia–dead-time–gain compliance maps (**Tables II, V** and **Figs. 4, 5**).
  - `rodar_sensibilidade_H.m`, `metricas_evento.m`, and `grafico_evento.m`: MATLAB batch execution, transient event-metric extraction, and plotting scripts for three-phase EMT validation (**Table VI**).
- **`simulink/`**: MATLAB/Simulink (R2024b, Simscape Electrical) three-phase electromagnetic transient (EMT) models for Scenario C5 (`MascaraDigitalC52.slx`) and Scenario C6 (`MascaraDigitalC62.slx`), scenario parameter files (`dados_cenarios_C5.txt`, `dados_cenarios_C6.txt`), and setup instructions (`LEIAME_SIMULACAO_C5_C6.txt`).
- **`data/`**: 24-hour normalized load profile (`curva_carga_24h.csv`) scaled from the Apuí isolated power plant (Amazonas, Brazil).
- **`docs/`**: Single-line schematic diagrams of the simulated contingencies (`Circuito-Cenario-C5.pdf` and `Circuito-Cenario-C6.pdf`).

## Requirements

- **Python 3.10+** with `numpy`, `scipy`, `pandas`, and `matplotlib` (for `code/*.py`).
- **MATLAB / Simulink R2024b** with **Simscape Electrical** (for `simulink/*.slx` and `code/*.m`), configured with the continuous variable-step stiff solver `ode23tb` ($\Delta t_{\max} = 100\,\mu\text{s}$, relative tolerance $10^{-4}$).

## Reproducing the Results

1. **Python scripts (Tables I–V and Figs. 3–5):**
   ```bash
   cd code
   python load_flow_and_dispatch.py
   python rom_and_compliance.py
