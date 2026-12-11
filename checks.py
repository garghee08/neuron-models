"""Self-checks for the neuron-models project.

Each check runs your function, compares it with known-good numbers and prints a
hint if something is off. They never show the answer: they tell you where to look.
"""
import numpy as np

OK = "✅"
NO = "❌"


def _friendly(fn):
    import functools
    @functools.wraps(fn)
    def wrapper(*a, **k):
        try:
            return fn(*a, **k)
        except Exception as e:
            print(f"{NO} {fn.__name__} could not run your code: {type(e).__name__}: {e}")
            print("   Usually this means a TODO is still unfinished (a `...` or `pass` left in), or a function returns the wrong shape.")
            return False
    return wrapper


def _report(passed, msg_ok, msg_fail):
    print(f"{OK} {msg_ok}" if passed else f"{NO} {msg_fail}")
    return passed


# ---------------------------------------------------------------- LIF
@_friendly
def check_lif(simulate_lif):
    """Expects simulate_lif(I, T, dt, ...) -> (t, V, spike_times)."""
    t, V, spikes = simulate_lif(I=1.5, T=1000.0, dt=0.1)
    ok1 = _report(len(spikes) == 0 and abs(V[-1] - (-55.0)) < 0.5,
                  "Sub-threshold input: no spikes, V settles near -55 mV (E_L + R*I).",
                  f"With I = 1.5 nA you got {len(spikes)} spikes and final V = {V[-1]:.1f} mV. "
                  "Expected 0 spikes and V near -55 mV. Check the sign of the leak term (E_L - V) and that R*I is in mV.")
    t, V, spikes = simulate_lif(I=3.0, T=1000.0, dt=0.1)
    ok2 = _report(70 <= len(spikes) <= 84,
                  f"Supra-threshold input: {len(spikes)} spikes in 1 s (expected ~77).",
                  f"With I = 3.0 nA you got {len(spikes)} spikes in 1 s; expected about 77. "
                  "Check the reset (V -> V_reset after a spike) and the refractory period (2 ms).")
    ok3 = _report(np.max(V) <= -50.0 + 1e-9,
                  "V never goes above threshold (it is reset on the same step).",
                  f"Max V was {np.max(V):.1f} mV. Reset V in the same time step that it crosses V_th.")
    return ok1 and ok2 and ok3


@_friendly
def check_lif_rate(lif_rate_analytic):
    I = np.array([1.5, 2.5, 3.0, 4.0])
    r = np.asarray(lif_rate_analytic(I), float)
    expected = np.array([0.0, 55.27, 77.01, 111.96])
    return _report(np.allclose(r, expected, atol=0.5),
                   "Analytical f-I curve matches (0, 55.3, 77.0, 112.0 Hz).",
                   f"Got {np.round(r, 2)} Hz, expected {expected} Hz. Hints: rate is 0 when R*I <= V_th - E_L; "
                   "ISI = t_ref + tau*ln((R*I + E_L - V_reset)/(R*I + E_L - V_th)); convert ms to Hz with 1000/ISI.")


# ---------------------------------------------------------------- HH
@_friendly
def check_gating(alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n):
    V = -65.0
    m = alpha_m(V) / (alpha_m(V) + beta_m(V))
    h = alpha_h(V) / (alpha_h(V) + beta_h(V))
    n = alpha_n(V) / (alpha_n(V) + beta_n(V))
    exp = (0.0529, 0.5961, 0.3177)
    return _report(np.allclose((m, h, n), exp, atol=2e-3),
                   "Resting gating values correct: m=0.053, h=0.596, n=0.318.",
                   f"At -65 mV you got m={m:.3f}, h={h:.3f}, n={n:.3f}; expected m=0.053, h=0.596, n=0.318. "
                   "Re-check each rate function against the table (watch the +/- signs and divisors).")


@_friendly
def check_hh(simulate_hh):
    """Expects simulate_hh(I_ext, T, dt) -> (t, V, m, h, n) with I_ext a function of t."""
    def nspikes(V):
        a = V > 0
        return int(np.sum(a[1:] & ~a[:-1]))
    t, V, *_ = simulate_hh(lambda t: 0.0, T=100.0, dt=0.01)
    ok1 = _report(abs(V[-1] + 65.0) < 0.5,
                  "No input: the neuron rests at -65 mV.",
                  f"No input gave final V = {V[-1]:.1f} mV; expected -65 mV. Check E_L = -54.387 and the initial gating values.")
    t, V, *_ = simulate_hh(lambda t: 10.0 if 10 <= t < 11 else 0.0, T=50.0, dt=0.01)
    ok2 = _report(nspikes(V) == 1 and 30 < V.max() < 50,
                  f"A 1 ms, 10 uA/cm^2 pulse fires one spike peaking at {V.max():.0f} mV.",
                  f"Pulse test: {nspikes(V)} spikes, peak {V.max():.1f} mV; expected 1 spike peaking near +39 mV.")
    t, V, *_ = simulate_hh(lambda t: 10.0, T=500.0, dt=0.01)
    n = nspikes(V[int(100 / 0.01):])
    ok3 = _report(25 <= n <= 31,
                  f"Constant 10 uA/cm^2 gives repetitive firing ({n} spikes in 400 ms, ~70 Hz).",
                  f"Constant 10 uA/cm^2 gave {n} spikes in the last 400 ms; expected ~28. "
                  "Check that every update uses the values from the previous step.")
    return ok1 and ok2 and ok3


@_friendly
def check_hh_threshold(I_rheobase):
    return _report(5.9 <= I_rheobase <= 6.6,
                   f"Repetitive-firing threshold {I_rheobase:.2f} uA/cm^2 (classic value ~6.2).",
                   f"You found {I_rheobase:.2f}; the classic value is about 6.2 uA/cm^2. "
                   "Count spikes only after the first 100 ms (ignore the onset transient) and use a fine current step.")
