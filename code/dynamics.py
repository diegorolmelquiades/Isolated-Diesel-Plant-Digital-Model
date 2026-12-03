"""Reduced-order frequency model of the aggregated diesel plant (single equivalent machine).
Swing equation 2H dw/dt = Pm - Pe (pu on online machine MVA base) and the speed loop of
Fig. 5 / Eq. (4): PI on speed error (output clamp, anti-windup), rate limiter, first-order
engine lag Tm, Pm saturation. Explicit fixed-step integration; step-halving checks convergence."""
import numpy as np
F0 = 60.0
def simulate(H, Kp, Ki, Pm0, dP, Pref=None, lim=0.3, rate=0.5, Tm=1.0, Pmin=0.0, Pmax=1.1,
             D=0.0, Td=0.0, t_end=20.0, t_ev=1.0, dt=1e-4, H_after=None, Pe_scale_after=1.0):
    """Pm0, dP in pu of machine base. Pref=None -> Pref = Pm0 (consistent initialization).
    H_after / Pe_scale_after: used for block trip (machine base changes after the event)."""
    Pref = Pm0 if Pref is None else Pref
    n = int(round(t_end/dt)); t = np.arange(n+1)*dt
    w = 1.0; xi = (Pm0-Pref)/Ki if Ki>0 else 0.0     # integrator so that PI output = Pm0-Pref
    y = Pm0; z = Pm0                                  # rate-limiter output, lag state
    buf = int(round(Td/dt)) if Td>0 else 0; delay = [Pm0]*(buf+1)
    f = np.empty(n+1); pm = np.empty(n+1)
    Hc = H; Pe0 = Pm0
    for k in range(n+1):
        ev = t[k] >= t_ev
        if ev and H_after is not None: Hc = H_after
        Pe = (Pe0*(Pe_scale_after if ev else 1.0) + (dP if ev else 0.0))*(1 + D*(w-1))
        e = 1.0 - w
        v = Kp*e + Ki*xi
        vs = min(max(v, -lim), lim)
        if not ((v > lim and e > 0) or (v < -lim and e < 0)): xi += e*dt   # clamping anti-windup
        u = Pref + vs
        y += np.clip(u - y, -rate*dt, rate*dt)                             # rate limiter
        delay.append(y); yd = delay.pop(0)
        z += (yd - z)/Tm*dt                                                # engine lag
        Pm = min(max(z, Pmin), Pmax)
        f[k] = F0*w; pm[k] = Pm
        w += (Pm - Pe)/(2*Hc)*dt
    return t, f, pm

def metrics(t, f, t_ev=1.0, band=(58.8, 61.2)):
    m = t >= t_ev
    tt, ff = t[m], f[m]
    nadir = ff.min()
    i20 = np.searchsorted(tt, t_ev+0.02)
    rocof = (ff[0]-ff[i20])/(tt[i20]-tt[0])
    out = np.where((ff < band[0]) | (ff > band[1]))[0]
    trec = 0.0 if len(out)==0 else tt[out[-1]] - t_ev
    if len(out) and out[-1] >= len(tt)-2: trec = np.inf
    pre = f[(t>=0.5)&(t<t_ev)]
    return dict(nadir=nadir, rocof=rocof, trec=trec, fss=ff[-1], pre_dev=np.max(abs(pre-F0)) if len(pre) else 0.0,
                overshoot=max(0.0, ff[np.argmin(ff):].max()-F0))

def g2(mt): return mt['nadir'] >= 54.0 and mt['trec'] <= 5.0

def simulate_vec(H, Kp, Ki, Pm0, dP, lim=0.3, rate=0.5, Tm=1.0, Pmax=0.88, t_end=20.0, t_ev=1.0, dt=1e-3, Td=0.0):
    """Vectorised version (Pref = Pm0, Td = 0, D = 0) returning nadir, trec, rocof arrays."""
    H, Kp, Ki = np.broadcast_arrays(np.asarray(H,float), np.asarray(Kp,float), np.asarray(Ki,float))
    w = np.ones(H.shape); xi = np.zeros(H.shape); y = np.full(H.shape, Pm0); z = y.copy()
    n = int(round(t_end/dt)); nadir = np.full(H.shape, 99.0); last_out = np.zeros(H.shape)
    f_ev = None; f20 = None
    nd = int(round(Td/dt)); buf = [y.copy() for _ in range(nd)]
    for k in range(n+1):
        t = k*dt; ev = t >= t_ev
        Pe = Pm0 + (dP if ev else 0.0)
        e = 1.0 - w
        v = Kp*e + Ki*xi
        vs = np.clip(v, -lim, lim)
        free = ~(((v > lim) & (e > 0)) | ((v < -lim) & (e < 0)))
        xi = xi + e*dt*free
        y = y + np.clip(Pm0 + vs - y, -rate*dt, rate*dt)
        if nd: buf.append(y.copy()); yd = buf.pop(0)
        else: yd = y
        z = z + (yd - z)/Tm*dt
        Pm = np.clip(z, 0.0, Pmax)
        f = 60*w
        if ev:
            nadir = np.minimum(nadir, f)
            outb = (f < 58.8) | (f > 61.2)
            last_out = np.where(outb, t - t_ev, last_out)
            if f_ev is None: f_ev = f.copy()
            if f20 is None and t >= t_ev + 0.02: f20 = f.copy()
        w = w + (Pm - Pe)/(2*H)*dt
    trec = np.where(last_out >= t_end - t_ev - 2*dt, np.inf, last_out)
    return nadir, trec, (f_ev - f20)/0.02
