"""Rebuild every figure in The "Pro Enough" Guide to Physics.

Run from anywhere:
  uv run --no-project --with numpy --with matplotlib --with scipy python figures/make_figures.py
Writes SVG files next to this script.
"""
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle, Circle
from scipy.integrate import solve_ivp

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK, GRAY = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#64748b"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "legend.frameon": False,
})
G = 9.81


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name)
    plt.close(fig)
    print("wrote", name)


def arrow(ax, p, q, color=INK, text=None, off=(0, 0), lw=2):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16, color=color, lw=lw))
    if text:
        ax.text(q[0] + off[0], q[1] + off[1], text, color=color, fontsize=12, ha="center", va="center")


# 1. Projectiles -------------------------------------------------------------
def fig_projectiles():
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    v0 = 30.0
    for ang, c in zip([15, 30, 45, 60, 75], [GRAY, GREEN, BLUE, GREEN, GRAY]):
        th = np.radians(ang)
        tf = 2 * v0 * np.sin(th) / G
        t = np.linspace(0, tf, 200)
        ax.plot(v0 * np.cos(th) * t, v0 * np.sin(th) * t - G * t**2 / 2, color=c, lw=1.8,
                label=f"{ang}°" if ang <= 45 else None)
        ax.text(v0 * np.cos(th) * tf / 2, (v0 * np.sin(th))**2 / (2 * G) + 0.8, f"{ang}°", ha="center", color=c)
    # 45 degrees with drag (baseball-like: m=0.145 kg, d=7.4 cm, Cd=0.35)
    k = 0.5 * 1.225 * 0.35 * np.pi * 0.037**2 / 0.145
    def rhs(t, s):
        x, y, vx, vy = s
        v = np.hypot(vx, vy)
        return [vx, vy, -k * v * vx, -G - k * v * vy]
    hit = lambda t, s: s[1]
    hit.terminal, hit.direction = True, -1
    s = solve_ivp(rhs, (0, 10), [0, 0, v0 / np.sqrt(2), v0 / np.sqrt(2)], events=hit, max_step=0.01)
    ax.plot(s.y[0], s.y[1], color=RED, lw=2.2, ls="--")
    ax.annotate("45° with air drag", (48, 14), (70, 33), color=RED, ha="center",
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlabel("horizontal distance x (m)")
    ax.set_ylabel("height y (m)")
    ax.set_ylim(0, 46)
    ax.set_xlim(0, 96)
    save(fig, "fig_projectiles.svg")


# 2. Free-body diagram on an incline -----------------------------------------
def fig_incline():
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    th = np.radians(25)
    L = 10
    ax.add_patch(Polygon([[0, 0], [L, 0], [0, L * np.tan(th)]], closed=True, fc="#e2e8f0", ec=INK))
    # block centred on the slope
    s = 4.6
    base = np.array([s * np.cos(th), L * np.tan(th) - s * np.sin(th)])
    u = np.array([np.cos(th), -np.sin(th)])      # down the slope
    n = np.array([np.sin(th), np.cos(th)])       # outward normal
    w, h = 1.6, 1.0
    corners = [base - u * w / 2, base + u * w / 2, base + u * w / 2 + n * h, base - u * w / 2 + n * h]
    ax.add_patch(Polygon(corners, closed=True, fc="#bfdbfe", ec=INK))
    c = base + n * h / 2
    arrow(ax, c, c + np.array([0, -2.6]), INK, "$mg$", (0.45, 0))
    arrow(ax, c, c + n * 2.4, BLUE, "$N$", (0.25, 0.25))
    arrow(ax, c, c - u * 2.2, GREEN, "$f$ (friction)", (0.2, 0.75))
    ax.plot([c[0], c[0] + 2.6 * np.sin(th) * np.cos(th)], [c[1], c[1] - 2.6 * np.cos(th)**2], ls=":", color=GRAY)
    ax.text(L - 2.0, 0.35, r"$\theta$", fontsize=13)
    ax.text(0.4, -0.9, "Weight splits into $mg\\sin\\theta$ along the slope and $mg\\cos\\theta$ into it.",
            fontsize=10, color=INK)
    ax.set_xlim(-0.5, L + 0.5)
    ax.set_ylim(-1.3, L * np.tan(th) + 0.8)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "fig_incline_fbd.svg")


# 3. Orbit integrators --------------------------------------------------------
def fig_orbits():
    GM = 4 * np.pi**2  # AU^3/yr^2
    dt, n = 0.01, 1000
    def run(method):
        r = np.array([1.0, 0.0]); v = np.array([0.0, 2 * np.pi])
        xs = [r.copy()]
        for _ in range(n):
            a = -GM * r / np.linalg.norm(r)**3
            if method == "euler":
                r, v = r + v * dt, v + a * dt
            else:
                v = v + a * dt
                r = r + v * dt
            xs.append(r.copy())
        return np.array(xs)
    fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.4))
    for ax, m, c, t in zip(axs, ["euler", "semi"], [RED, BLUE], ["Plain Euler", "Semi-implicit Euler"]):
        p = run(m)
        ax.plot(p[:, 0], p[:, 1], color=c, lw=1.2)
        ax.plot(0, 0, "o", color="#f59e0b", ms=10)
        ax.set_aspect("equal")
        ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6)
        ax.set_xlabel("x (AU)")
        ax.set_title(t + " (10 years)", color=c, fontsize=11)
    axs[0].set_ylabel("y (AU)")
    save(fig, "fig_orbit_integrators.svg")


# 4. Resonance ---------------------------------------------------------------
def fig_resonance():
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    r = np.linspace(0.01, 2.5, 600)
    for zeta, c in zip([0.05, 0.1, 0.25, 0.5], [RED, BLUE, GREEN, GRAY]):
        amp = 1 / np.sqrt((1 - r**2)**2 + (2 * zeta * r)**2)
        ax.plot(r, amp, color=c, lw=2, label=rf"$\zeta = {zeta}$")
    ax.set_xlabel(r"driving frequency / natural frequency  ($\omega/\omega_0$)")
    ax.set_ylabel("amplitude / static stretch")
    ax.set_ylim(0, 11)
    ax.legend()
    save(fig, "fig_resonance.svg")


# 5. Standing waves ------------------------------------------------------------
def fig_standing():
    fig, axs = plt.subplots(3, 1, figsize=(6.5, 3.6), sharex=True)
    x = np.linspace(0, 1, 400)
    for n, ax in zip([1, 2, 3], axs):
        for ph, a in zip(np.linspace(0, np.pi, 5), [1, .6, .3, .6, 1]):
            ax.plot(x, np.sin(n * np.pi * x) * np.cos(ph), color=BLUE, alpha=a, lw=1.4)
        ax.plot([0, 1], [0, 0], "o", color=RED, ms=6)
        ax.set_yticks([]); ax.spines["left"].set_visible(False)
        ax.text(1.02, 0, f"n = {n}:  L = {n}" + r"$\lambda$/2" if n > 1 else "n = 1:  L = " + r"$\lambda$/2",
                va="center", fontsize=11)
        ax.set_ylim(-1.2, 1.2)
    axs[-1].set_xlabel("position along the string, x / L")
    fig.subplots_adjust(right=0.75)
    fig.savefig(OUT / "fig_standing_waves.svg", bbox_inches="tight"); plt.close(fig)
    print("wrote fig_standing_waves.svg")


# 6. RC circuit -------------------------------------------------------------------
def fig_rc():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    tau = 1.0
    t = np.linspace(0, 5, 400)
    ax.plot(t, 1 - np.exp(-t / tau), color=BLUE, lw=2.2, label="charging: $V_C/V_0 = 1 - e^{-t/RC}$")
    ax.plot(t, np.exp(-t / tau), color=RED, lw=2.2, label="discharging: $V_C/V_0 = e^{-t/RC}$")
    for k in range(1, 5):
        ax.axvline(k, color=GRAY, lw=0.6, ls=":")
    ax.plot(1, 1 - np.exp(-1), "o", color=BLUE); ax.text(1.08, 0.6, "63%", color=BLUE)
    ax.plot(1, np.exp(-1), "o", color=RED); ax.text(1.08, 0.39, "37%", color=RED)
    ax.set_xlabel("time in units of $\\tau = RC$")
    ax.set_ylabel("capacitor voltage / $V_0$")
    ax.legend(loc="center right")
    save(fig, "fig_rc.svg")


# Rocket model shared by figures 7-8 (same numbers as the guide's code) ------------
T_PTS = np.array([0.00, 0.05, 0.20, 0.35, 0.50, 1.70, 1.85])
F_PTS = np.array([0.0, 6.0, 14.0, 6.0, 4.5, 4.5, 0.0])
M_DRY, M_PROP, RHO, CD, DIAM = 0.062, 0.012, 1.225, 0.5, 0.025
AREA = np.pi * (DIAM / 2)**2
I_TOTAL = np.trapezoid(F_PTS, T_PTS)


def thrust(t):
    return np.interp(t, T_PTS, F_PTS, left=0.0, right=0.0)


def fly(cd):
    tt = np.linspace(0, T_PTS[-1], 400)
    cum = np.concatenate([[0], np.cumsum((thrust(tt[1:]) + thrust(tt[:-1])) / 2 * np.diff(tt))])
    mass = lambda t: M_DRY + M_PROP * (1 - np.interp(t, tt, cum) / I_TOTAL)
    def rhs(t, s):
        y, v = s
        a = (thrust(t) - 0.5 * RHO * cd * AREA * v * abs(v)) / mass(t) - G
        if y <= 0 and a < 0:
            a = 0.0
        return [v, a]
    ap = lambda t, s: s[1] if t > T_PTS[-1] else 1.0
    ap.terminal, ap.direction = True, -1
    return solve_ivp(rhs, (0, 60), [0, 0], events=ap, max_step=0.01)


def fig_thrust():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    t = np.linspace(0, 2.0, 500)
    ax.fill_between(t, thrust(t), color="#bfdbfe")
    ax.plot(t, thrust(t), color=BLUE, lw=2.2)
    avg = I_TOTAL / T_PTS[-1]
    ax.axhline(avg, color=RED, ls="--", lw=1.4)
    ax.text(0.8, avg + 0.6, f"average thrust ≈ {avg:.1f} N", color=RED, ha="center")
    ax.text(0.95, 2.0, f"shaded area = total impulse ≈ {I_TOTAL:.1f} N·s", ha="center", color=INK)
    ax.annotate("ignition spike", (0.2, 14), (0.55, 12.5), arrowprops=dict(arrowstyle="->", color=INK))
    ax.annotate("sustain phase", (1.5, 4.5), (1.55, 8.5), arrowprops=dict(arrowstyle="->", color=INK))
    ax.set_xlabel("time since ignition (s)")
    ax.set_ylabel("thrust (N)")
    ax.set_ylim(0, 15.5)
    save(fig, "fig_thrust_curve.svg")


def fig_flight():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.3))
    for cd, c, lab in [(0.0, GRAY, "no drag"), (0.5, BLUE, "with drag ($C_d$ = 0.5)")]:
        s = fly(cd)
        a1.plot(s.t, s.y[0], color=c, lw=2, label=lab)
        a2.plot(s.t, s.y[1], color=c, lw=2, label=lab)
        a1.plot(s.t[-1], s.y[0][-1], "o", color=c)
    for a in (a1, a2):
        a.axvspan(0, T_PTS[-1], color="#fee2e2")
        a.set_xlabel("time (s)")
    a1.text(2.3, 40, "burn", color=RED)
    a1.set_ylabel("altitude (m)")
    a2.set_ylabel("vertical speed (m/s)")
    a1.legend(loc="upper left", fontsize=9)
    save(fig, "fig_flight_profile.svg")


# 9. Rocket CP vs CG -----------------------------------------------------------------
def fig_cpcg():
    fig, ax = plt.subplots(figsize=(6.5, 2.4))
    L, r = 10.0, 0.5
    ax.add_patch(Polygon([[0, 0], [2, r], [2, -r]], closed=True, fc="#e2e8f0", ec=INK))
    ax.add_patch(Rectangle((2, -r), L - 2, 2 * r, fc="#e2e8f0", ec=INK))
    for sgn in (1, -1):
        ax.add_patch(Polygon([[L - 1.8, sgn * r], [L, sgn * (r + 1.2)], [L, sgn * r]], closed=True, fc="#94a3b8", ec=INK))
    cg, cp = 5.4, 7.2
    ax.add_patch(Circle((cg, 0), 0.32, fc="white", ec=BLUE, lw=2))
    ax.plot([cg - 0.32, cg + 0.32], [0, 0], color=BLUE); ax.plot([cg, cg], [-0.32, 0.32], color=BLUE)
    ax.add_patch(Circle((cp, 0), 0.32, fc=RED, ec=RED))
    ax.text(cg, 1.0, "CG", color=BLUE, ha="center", fontsize=12)
    ax.text(cp, 1.0, "CP", color=RED, ha="center", fontsize=12)
    ax.annotate("", (cp, -1.15), (cg, -1.15), arrowprops=dict(arrowstyle="<->", color=INK))
    ax.text((cg + cp) / 2, -1.6, "margin ≈ 1–2 body diameters", ha="center", fontsize=10)
    ax.text(0.2, 1.25, "nose", fontsize=10, color=GRAY)
    ax.text(L - 0.6, 1.9, "fins", fontsize=10, color=GRAY)
    ax.set_xlim(-0.3, L + 0.5); ax.set_ylim(-2.0, 2.2)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "fig_rocket_cp_cg.svg")


# 10. Phone drop test (synthetic, labelled as such in the guide) ---------------------
def fig_drop():
    rng = np.random.default_rng(7)
    t = np.arange(0, 2.0, 0.005)
    a = np.full_like(t, 9.81)
    fall = (t > 0.60) & (t < 0.60 + 0.452)
    a[fall] = 0.0
    impact = (t >= 1.052) & (t < 1.12)
    a[impact] = 9.81 + 35 * np.sin((t[impact] - 1.052) / 0.068 * np.pi)
    a += rng.normal(0, 0.25, t.size)
    fig, ax = plt.subplots(figsize=(6.5, 3.1))
    ax.plot(t, a, color=BLUE, lw=1.2)
    ax.axvspan(0.60, 1.052, color="#dcfce7")
    ax.text(0.826, 22, "free fall:\nreads ≈ 0", ha="center", color=GREEN)
    ax.text(0.25, 13, "held still:\nreads ≈ g", ha="center", color=INK)
    ax.text(1.3, 33, "lands on\na cushion", color=RED)
    ax.set_xlabel("time (s)")
    ax.set_ylabel("accelerometer magnitude (m/s²)")
    save(fig, "fig_drop_test.svg")


if __name__ == "__main__":
    fig_projectiles(); fig_incline(); fig_orbits(); fig_resonance(); fig_standing(); fig_rc()
    fig_thrust(); fig_flight(); fig_cpcg(); fig_drop()
