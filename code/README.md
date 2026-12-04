# Python & MATLAB Scripts — Release v1.0.1 (Reproduces the LATAM Manuscript)

Python 3.10+, install dependencies via `pip install -r requirements.txt`.
Run the Python scripts from this folder (`code/`) in the order below (each script writes the JSON/NPZ files read by subsequent scripts):

| Order | Script | Reproduces |
|---|---|---|
| 1 | `steady_state.py` | **Table II** (dispatch, fuel, cost, $\text{CO}_2$), **Table III** ($N-1$ reserve), **Fig. 3** data, and 24-h load flow (`steady_state_results.json`) |
| 2 | `lf_vs_simscape.py` | **Table I** (load-flow cross-validation against Simscape Electrical) |
| 3 | `corrected_events.py` | $\Delta P$ and $P_{m0}$ of C5/C6 computed from the load flow; step-halving convergence check (`corrected_events.json`) |
| 4 | `table_events.py` | **Table IV** (contingency event benchmarks C1–C6) |
| 5 | `tuning_map.py` | **Fig. 4** data and robust $(K_p, K_i)$ pairs (`tuning_map.npz`, ~10 min) |
| 6 | `deadtime_check.py` | **Table V** (dead-time tolerance verification: 75 ms / 100 ms statements) |
| 7 | `itae_benchmark2.py` | **Table V** (ITAE benchmark comparison) |
| 8 | `extra_analyses.py` | **Table V** ($T_m$ sensitivity and EMT initial conditions, Section IV-E) |
| 9 | `fuel_curve_sensitivity.py` | Fuel-saving sensitivity range (0.8–3.0 %) |
| 10 | `figures.py`, `fig_loop.py`, `graphical_abstract.py` | **Figs. 3–5** (and schematic/graphical abstract) |
| 11 | `plot_emt_vs_rom.py` | **Fig. 6** (EMT $\times$ ROM overlay using `emt_C5_H05.csv` and `emt_C6_H05.csv`) |

### MATLAB / Simulink Verification Scripts (Table VI)
- `rodar_sensibilidade_H.m`, `metricas_evento.m`, and `grafico_evento.m`: Batch execution across $H \in \{0.5, 1.0, 1.5\}\text{ s}$, transient event-metric extraction, and frequency plots for **Table VI** (run in MATLAB R2024b with `../simulink/MascaraDigitalC52.slx` or `../simulink/MascaraDigitalC62.slx` open; see `../simulink/LEIAME_SIMULACAO_C5_C6.txt`).

### Supporting Modules
- `dynamics.py`: Holds the reduced-order frequency model (ROM), Eqs. (5)–(8), with $T_m = 1.0\text{ s}$.
- `validate_vs_simscape.py`: Reproduces the comparison with the preliminary EMT configuration (kept for the record; not in the paper).
