"""Overlay of EMT (Simulink) and reduced-order frequency responses (figure requested in review).
Export from Simulink, for each case, a CSV with two columns: time (s), frequency (Hz),
e.g. writematrix([tout, f_Hz], 'emt_C5_H05.csv'). The event must occur at t = 1 s.
Usage: python plot_emt_vs_rom.py emt_C5_H05.csv emt_C6_H05.csv"""
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from dynamics import simulate
plt.rcParams.update({'font.family':'serif','font.size':8,'savefig.dpi':600})
ev = json.load(open('corrected_events.json'))['events']
files = sys.argv[1:3] if len(sys.argv) >= 3 else ['emt_C5_H05.csv', 'emt_C6_H05.csv']
fig, axs = plt.subplots(2, 1, figsize=(3.45, 3.4), sharex=True)
for ax, c, fn in zip(axs, ['C5', 'C6'], files):
    d = ev[c]; t, f, _ = simulate(0.5, 5, 1.25, d['Pm0'], d['dP'], Pmax=0.88, Td=0.05, dt=5e-4)
    ax.plot(t - 1, f, 'k--', label='ROM')
    emt = np.loadtxt(fn, delimiter=','); ax.plot(emt[:, 0] - 1, emt[:, 1], 'k-', lw=0.8, label='EMT')
    ax.axhspan(58.8, 61.2, color='0.92', lw=0); ax.set_ylabel('f (Hz)'); ax.set_ylim(55.5, 61.5)
    ax.text(0.98, 0.08, f'({"a" if c=="C5" else "b"}) {c}, H = 0.5 s', transform=ax.transAxes, ha='right')
axs[0].legend(frameon=False, loc='lower center', ncol=2, bbox_to_anchor=(0.5, 1.0))
axs[1].set_xlabel('Time after event (s)'); axs[1].set_xlim(-0.5, 10)
fig.tight_layout(); fig.savefig('../fig/fig_emt_vs_rom.png', bbox_inches='tight'); print('saved ../fig/fig_emt_vs_rom.png')
