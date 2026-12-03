# Python scripts — release v1.0.1 (reproduces the LATAM manuscript)

Replace the folder `code/` of the repository with these files. Python 3.10+, `pip install -r requirements.txt`.
Run from this folder, in this order (each script writes the JSON/NPZ files that the next ones read):

| Order | Script | Reproduces |
|---|---|---|
| 1 | `steady_state.py` | Table III, Table IV, Fig. 3 data, 24 h load flow (`steady_state_results.json`) |
| 2 | `lf_vs_simscape.py` | Table I |
| 3 | `corrected_events.py` | ΔP and Pm0 of C5/C6 computed from the load flow; step-halving check (`corrected_events.json`) |
| 4 | `table_events.py` | Table V |
| 5 | `tuning_map.py` | Fig. 4 data, robust pairs (`tuning_map.npz`, ~10 min) |
| 6 | `deadtime_check.py` | dead-time tolerance (75 ms / 100 ms statements) |
| 7 | `itae_benchmark2.py` | ITAE benchmark, Table VI |
| 8 | `extra_analyses.py` | Tm sensitivity and EMT initial conditions (Section IV-E) |
| 9 | `fuel_curve_sensitivity.py` | 0.8–3.0 % saving range |
| 10 | `figures.py`, `fig_loop.py`, `graphical_abstract.py` | Figs. 1–5 and graphical abstract |
| 11 | `plot_emt_vs_rom.py` | EMT × ROM overlay (needs CSV exported from Simulink) |

`validate_vs_simscape.py` reproduces the comparison with the preliminary EMT configuration (kept for the record; not in the paper).
`dynamics.py` holds the reduced-order model, Eqs. (5)–(8).
