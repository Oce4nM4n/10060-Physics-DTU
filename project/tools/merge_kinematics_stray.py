"""Merge the parallel kinematics implementation into the canonical notebook.

WHY
---
project/notebooks/Kinematics/ contained TWO near-duplicate notebooks:

    kinematics-1d_main.ipynb   (canonical, 37 cells)
    kinematics_1d_main.ipynb   (parallel implementation, 31 cells)

The project brief says: "Do not discard useful existing code simply because a
new implementation is being created."  A cell-by-cell diff shows that the two
notebooks are genuinely DIFFERENT implementations of the same topic, so the
stray cannot simply be deleted and the canonical cannot simply win.

WHAT THE DIFF FOUND
-------------------
Shared: every helper except one (position_const_accel, velocity_const_accel,
free_fall_roots, braking_distance, displacement_from_v, integrate_free_fall,
propagate_uncertainty, show_figure).

CONFLICT: `rc_car_profile` exists in both with DIFFERENT signatures -
the canonical returns the tuple (t_acc, t_cruise_end, t_end, v_peak) and
REFUSES a track too short to reach the speed cap; the parallel one returns a
dict and handles the triangular (no-cruise) case.  Copying the parallel
version verbatim would have silently broken the canonical's cell 14.

UNIQUE TO THE PARALLEL NOTEBOOK (all preserved here):
  1. the bang-bang (time-optimal) TRIANGULAR profile for a short track, with
     the closed-form cross-check t3 = L/v + (v/2)(1/a_acc + 1/a_brake);
  2. the through-the-Earth transit TIME found with a terminal EVENT
     (eom_inside / at_centre), independent of the canonical's analytic
     quarter-period;
  3. the December 2025 Q2 two-phase acceleration exam item;
  4. an independent landing-time route: a fixed-step velocity-Verlet stepper
     plus Brent's root-finding on the interpolated trajectory, which checks
     the canonical's event-based integration from a second direction.

NOT PRESERVED (and why):
  * `record` - the parallel notebook's self-check helper.  The canonical's
    `check` helper is strictly better (prints a PASS/FAIL line per check).
  * `G_CONST` and `RHO_EARTH` - defined in the parallel notebook's imports
    cell and never used by any of its cells.  Dead constants.
  * the parallel notebook's own self-check cells - the canonical's self-check
    already contains all fourteen of the same assertions (K3-P09 = 57.5 s,
    K3-P12b = 7.91e3 m/s, K3-P04 = 37.3 m, K3-P06 = 19.2 m/s, ...) and prints
    a better PASS/FAIL summary.

RUN
---
    .venv/bin/python -I project/tools/merge_kinematics_stray.py            # dry run
    .venv/bin/python -I project/tools/merge_kinematics_stray.py --apply

After --apply the stray is deleted; the canonical is the single deliverable.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NB = ROOT / "project" / "notebooks" / "Kinematics"
CANONICAL = NB / "kinematics-1d_main.ipynb"
STRAY = NB / "kinematics_1d_main.ipynb"


def code_cell(text: str) -> dict:
    """A fresh nbformat code cell from a source string."""
    lines = text.strip("\n").splitlines()
    src = [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines else [])
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": src}


CELL_BANGBANG = code_cell('''
"""5.3b  The bang-bang (time-optimal) profile for a track too short to cruise.

Merged from the parallel implementation of this notebook.  `rc_car_profile`
above REFUSES a track that is too short to reach v_max and brake again; the
time-optimal answer in that case is the TRIANGULAR profile: accelerate to a
lower peak speed and brake immediately.  The function below handles both
regimes and is checked against a closed form.
"""


def rc_car_profile_bangbang(track_len, speed_cap, accel, decel):
    """Time-optimal accelerate-(maybe cruise)-brake profile.

    Returns a dict with the peak speed, the phase durations and the total
    time.  When the track is too short to reach `speed_cap` and brake again,
    the profile is triangular (no cruise phase) and the peak speed is
    v_peak = sqrt(2 L / (1/accel + 1/decel)).
    """
    if track_len <= 0.0 or speed_cap <= 0.0 or accel <= 0.0 or decel <= 0.0:
        raise ValueError("track_len, speed_cap, accel and decel must all be positive")
    d_acc = speed_cap**2 / (2 * accel)
    d_brake = speed_cap**2 / (2 * decel)
    if track_len < d_acc + d_brake:
        # the car never reaches the speed cap: triangular profile
        v_peak = np.sqrt(2 * track_len / (1 / accel + 1 / decel))
        t1 = v_peak / accel
        t2 = v_peak / decel
        return dict(triangular=True, v_peak=v_peak, t1=t1, t2=t2,
                    cruise=0.0, t3=t1 + t2)
    t1 = speed_cap / accel
    t2 = speed_cap / decel
    cruise = (track_len - d_acc - d_brake) / speed_cap
    return dict(triangular=False, v_peak=speed_cap, t1=t1, t2=t2,
                cruise=cruise, t3=t1 + cruise + t2)


prof = rc_car_profile_bangbang(L, v_max, a_acc, a_brake)
t3_closed = L / v_max + 0.5 * v_max * (1 / a_acc + 1 / a_brake)

print(f"distance to reach v_max       = {v_max**2/(2*a_acc):.3f} m")
print(f"distance to brake from v_max  = {v_max**2/(2*a_brake):.3f} m")
print(f"cruising distance             = {L - v_max**2/(2*a_acc) - v_max**2/(2*a_brake):.3f} m")
print(f"t1 (accelerating)             = {prof['t1']:.4f} s")
print(f"cruise time                   = {prof['cruise']:.4f} s")
print(f"t2 (braking)                  = {prof['t2']:.4f} s")
print(f"t3 (total, analytic)          = {prof['t3']:.4f} s")
print(f"closed form L/vmax + 1/2 vmax(1/a_acc + 1/a_brake) = {t3_closed:.4f} s")
assert abs(prof["t3"] - t3_closed) < 1e-9

# --- the triangular case: a track too short to reach the speed cap ---
L_short = 30.0     # less than d_acc + d_brake = 75 m for the default inputs [m]
prof_short = rc_car_profile_bangbang(L_short, v_max, a_acc, a_brake)
print()
print(f"short track L = {L_short:.1f} m -> triangular profile: "
      f"v_peak = {prof_short['v_peak']:.4f} m/s, "
      f"t1 = {prof_short['t1']:.4f} s, t2 = {prof_short['t2']:.4f} s, "
      f"t3 = {prof_short['t3']:.4f} s")
assert prof_short["triangular"] is True
# the triangular profile must satisfy the same distance equation
assert abs(0.5 * prof_short["v_peak"] * prof_short["t1"]
           + 0.5 * prof_short["v_peak"] * prof_short["t2"] - L_short) < 1e-9
# and it must join the trapezoidal branch continuously at L = d_acc + d_brake
L_edge = v_max**2 / (2 * a_acc) + v_max**2 / (2 * a_brake)
prof_edge = rc_car_profile_bangbang(L_edge, v_max, a_acc, a_brake)
assert abs(prof_edge["v_peak"] - v_max) < 1e-9
assert abs(prof_edge["t3"] - (v_max / a_acc + v_max / a_brake)) < 1e-9
''')

CELL_EARTH_EVENT = code_cell('''
"""K3-P12b: the transit time to the centre of the Earth, found with an event.

Merged from the parallel implementation of this notebook.  The cell above finds
the speed at the centre analytically and checks it with an ODE integration.
This cell takes the DIFFERENT numerical route of a terminal EVENT, so the
transit TIME is obtained from the integrator instead of from the closed form.
"""
# Analytic route:  a dx = v dv  ->  integrate from (x = R, v = 0) to (x = 0, v = v)
#   -g/R * [x^2/2]_R^0 = [v^2/2]_0^v   ->   gR/2 = v^2/2   ->   v = sqrt(g R)
v_centre_analytic = np.sqrt(G_EARTH * R_EARTH)
v_centre_const_g = np.sqrt(2 * G_EARTH * R_EARTH)


def eom_inside(t, s):
    """Inside the Earth: a(x) = -(x/R) g, with x measured from the centre."""
    x, v = s
    return [v, -(x / R_EARTH) * G_EARTH]


def at_centre(t, s):
    """Terminal event: the stone has reached x = 0."""
    return s[0]


at_centre.terminal = True
at_centre.direction = -1

sol_centre = solve_ivp(eom_inside, (0.0, 3000.0), [R_EARTH, 0.0],
                        events=at_centre, rtol=1e-12, atol=1e-10, max_step=1.0)
# x is measured outwards from the centre, so the stone's velocity is negative:
v_centre_num = abs(float(sol_centre.y_events[0][0][1]))
t_centre_num = float(sol_centre.t_events[0][0])
t_centre_analytic = 0.5 * np.pi * np.sqrt(R_EARTH / G_EARTH)

print("K3-P12b  stone dropped through the Earth, a = -(x/R) g")
print(f"  analytic, with R = {R_EARTH:.4g} m  : v = {v_centre_analytic:.1f} m/s "
      f"= {v_centre_analytic/1000:.3f} km/s")
print(f"  numerical ODE integration             : v = {v_centre_num:.1f} m/s "
      f"= {v_centre_num/1000:.3f} km/s")
print(f"  time to the centre (from the event)   : {t_centre_num:.1f} s "
      f"= {t_centre_num/60:.1f} min")
print(f"  analytic transit time (pi/2)sqrt(R/g)  : {t_centre_analytic:.1f} s "
      f"= {t_centre_analytic/60:.1f} min")
print(f"  part (a), constant g                  : v = {v_centre_const_g:.1f} m/s")
print(f"  ratio (a)/(b) = sqrt(2) = {v_centre_const_g/v_centre_analytic:.6f}  "
      f"(the constant-g answer is too big)")

assert abs(v_centre_analytic - 7.91e3) < 40
assert abs(v_centre_num - v_centre_analytic) / v_centre_analytic < 1e-6
assert abs(t_centre_num - t_centre_analytic) < 1e-3
''')

CELL_DEC2025 = code_cell('''
"""December 2025 Q2: two-phase acceleration (the official answer is 1.75 m).

Merged from the parallel implementation of this notebook.  From rest, a =
1.00 m/s^2 for 1.00 s and then a = 0.500 m/s^2 for 1.00 s: the acceleration
changes at t = 1.00 s, so the second interval must start from the velocity
reached at the end of the first one.
"""
# --- December 2025 Q2: from rest, a = 1.00 m/s^2 for 1.00 s, then
#     a = 0.500 m/s^2 for 1.00 s -------------------------------------------
s_phase1 = 0.5 * 1.00 * 1.00**2          # distance in the first second   [m]
v_after_phase1 = 1.00 * 1.00             # velocity at t = 1.00 s         [m/s]
s_phase2 = v_after_phase1 * 1.00 + 0.5 * 0.500 * 1.00**2   # second second [m]

print("December 2025 Q2  two-phase acceleration")
print(f"  distance in the first second  = {s_phase1:.3f} m")
print(f"  velocity at t = 1.00 s        = {v_after_phase1:.3f} m/s")
print(f"  distance in the second second = {s_phase2:.3f} m")
print(f"  total = {s_phase1 + s_phase2:.3f} m   (official: 1.75 m)")
assert abs(s_phase1 + s_phase2 - 1.75) < 1e-9
''')

CELL_BRENT = code_cell('''
"""Self-check quantity 15: the landing time by a second, independent route.

Merged from the parallel implementation of this notebook.  The self-check above
finds the landing time with a terminal EVENT of an adaptive ODE integration.
This cell finds the same time by a completely different route: a fixed-step
velocity-Verlet stepper (which is EXACT for constant acceleration) followed by
Brent's root-finding on the piecewise-linear interpolant of the resulting
trajectory.  Two independent methods agreeing is a much stronger statement
than either one alone.
"""


def landing_time_brent(height, speed, gravity, t_stop, step):
    """Landing time from a Verlet trajectory, bracketed by Brent's method."""
    t_num, y_num, _ = integrate_free_fall_verlet(height, speed, gravity,
                                                 t_stop, step)
    return brentq(lambda t: float(np.interp(t, t_num, y_num)), 0.0, t_stop)


t_land_brent = landing_time_brent(H_ROOF, 0.0, G_ROOF, 2.0, 0.001)
print(f"landing time by Verlet + Brent : {t_land_brent:.9f} s")
print(f"landing time by the ODE event  : {t_land_num:.9f} s")
print(f"landing time from sqrt(2h/g)   : {t_land_analytic:.9f} s")
assert abs(t_land_brent - t_land_analytic) / t_land_analytic < 1e-6
''')

CHECK_15 = '''
# 15 -- the landing time found a second way: a Verlet stepper plus Brent's method
RESULTS.append(check(
    "15 landing time by Verlet + Brent = the event-based integration",
    abs(t_land_brent - t_land_num) / t_land_num < 1e-6
    and abs(t_land_brent - t_land_analytic) / t_land_analytic < 1e-6,
    f"t = {t_land_brent:.9f} s vs {t_land_num:.9f} s (event) and "
    f"{t_land_analytic:.9f} s (analytic), tol 1e-6"))
'''


def src_of(cell: dict) -> str:
    s = cell.get("source", "")
    return "".join(s) if isinstance(s, list) else s


def set_src(cell: dict, text: str) -> None:
    lines = text.split("\n")
    cell["source"] = [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines else [])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true",
                    help="write the merged notebook and delete the stray")
    args = ap.parse_args()

    if not CANONICAL.exists() or not STRAY.exists():
        print("both notebooks must exist for the merge")
        return 1

    nb = json.loads(CANONICAL.read_text(encoding="utf-8"))
    cells = nb["cells"]
    texts = [src_of(c) for c in cells]

    # --- locate the insertion points by content, not by index ---------------
    def index_of(pred, what):
        for i, t in enumerate(texts):
            if pred(t):
                return i
        raise SystemExit(f"could not find the insertion point: {what}")

    i_rc = index_of(lambda t: "Area under v(t), and the RC-car accelerate-cruise-brake" in t,
                    "the RC-car profile cell (section 5)")
    i_earth = index_of(lambda t: "Stone dropped through the Earth's centre" in t,
                       "the K3-P12 cell")
    i_exam = index_of(lambda t: "Summer Test 2025, Q4  (two balls" in t,
                      "the exam-items cell")
    i_selfq = index_of(lambda t: "Self-check inputs" in t,
                       "the self-check-quantities cell")
    i_checks = index_of(lambda t: "14 sympy roots of the ground quadratic" in t,
                        "the checks 06-14 cell")

    print(f"insertion points: RC-car cell {i_rc}, K3-P12 cell {i_earth}, "
          f"exam cell {i_exam}, self-check quantities cell {i_selfq}, "
          f"checks cell {i_checks}")

    # --- the imports cell needs brentq for the new self-check --------------
    i_imports = index_of(lambda t: "Imports and configuration" in t, "the imports cell")
    imp = texts[i_imports]
    if "brentq" not in imp:
        lines = imp.split("\n")
        last_scipy = max((k for k, l in enumerate(lines) if l.startswith("from scipy")),
                         default=None)
        if last_scipy is None:
            last_scipy = max((k for k, l in enumerate(lines) if l.startswith("import ")),
                             default=0)
        lines.insert(last_scipy + 1, "from scipy.optimize import brentq")
        set_src(cells[i_imports], "\n".join(lines))
        print("  added 'from scipy.optimize import brentq' to the imports cell")

    # --- the new self-check assertion --------------------------------------
    chk = texts[i_checks]
    if "15 landing time by Verlet + Brent" not in chk:
        set_src(cells[i_checks], chk.rstrip("\n") + "\n" + CHECK_15)
        print("  added self-check 15")

    # --- insert the four merged cells ---------------------------------------
    # Insert from the BACK so the earlier indices stay valid.
    new_cells = [
        (i_selfq + 1, CELL_BRENT),
        (i_exam + 1, CELL_DEC2025),
        (i_earth + 1, CELL_EARTH_EVENT),
        (i_rc + 1, CELL_BANGBANG),
    ]
    for pos, cell in new_cells:
        cells.insert(pos, cell)

    print(f"canonical notebook: {len(cells)} cells "
          f"(was {len(cells) - len(new_cells)})")

    if not args.apply:
        print("\ndry run - pass --apply to write the notebook and delete the stray")
        return 0

    CANONICAL.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n",
                         encoding="utf-8")
    STRAY.unlink()
    print(f"wrote {CANONICAL.name} and deleted {STRAY.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
