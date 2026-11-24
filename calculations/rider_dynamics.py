"""
Rider-dynamics checks for the MODULAR FLOW waterslide.

Inputs are the measured values from the Onshape model (assembly endpoint
measurements and module minimum path radii). Running this reproduces the
tables in the README.

Assumptions (same as the original report):
  - ideal energy conservation for exit speed (no friction / water drag)
  - 2.5 m/s entry speed for the "with entry speed" case
  - 8.0 m/s reference exit speed for comparing configurations
  - normal acceleration a_n = v^2 / R at assumed local speeds of 5 and 8 m/s
  - friction case: mu = 0.10, each layout treated as one equivalent
    straight incline (no water drag, no curvature effects on friction)
"""
import math

G = 9.81          # m/s^2
V_ENTRY = 2.5     # m/s
V_REF = 8.0       # m/s
MU = 0.10         # assumed rider-trough friction coefficient

# config: (end-to-end chord [m], vertical drop [m]) measured in Onshape
CONFIGS = {
    1: (21.204, 2.637),
    2: (22.749, 6.507),
    3: (20.025, 4.582),
    4: (24.927, 5.267),
}

# module: measured minimum path radius [m]
MODULE_RMIN = {
    "Double dip": 1.980,
    "S-bend": 5.877,
    "Angled": 1.735,
    "Angled-up": 2.367,
}


def exit_speed(drop, v0=0.0):
    """Ideal exit speed from energy conservation: v = sqrt(v0^2 + 2gH)."""
    return math.sqrt(v0**2 + 2 * G * drop)


def main():
    print("Configuration speeds")
    print(f"{'Cfg':>3} {'Chord m':>8} {'Drop m':>7} {'Angle':>6} "
          f"{'v0=0':>6} {'v0=2.5':>7} {'Loss J/kg':>9}")
    for cfg, (chord, drop) in CONFIGS.items():
        angle = math.degrees(math.asin(drop / chord))
        v_a = exit_speed(drop)
        v_b = exit_speed(drop, V_ENTRY)
        # energy per kg that must be dissipated to exit at <= 8 m/s
        loss = max(0.0, (v_b**2 - V_REF**2) / 2)
        print(f"{cfg:>3} {chord:>8.3f} {drop:>7.3f} {angle:>5.1f}° "
              f"{v_a:>6.2f} {v_b:>7.2f} {loss:>9.1f}")

    # Friction-adjusted exit speed on an equivalent straight incline
    # (method from my handwritten calcs, page 3):
    #   v_f = sqrt(v0^2 + 2g(H - mu * D_h)),  D_h = horizontal run
    print(f"\nFriction-adjusted exit speed (mu = {MU}, equivalent straight incline)")
    print(f"{'Cfg':>3} {'D_h m':>7} {'theta':>6} {'a m/s2':>7} {'v_exit':>7}")
    for cfg, (chord, drop) in CONFIGS.items():
        d_h = math.sqrt(chord**2 - drop**2)
        theta = math.atan(drop / d_h)
        accel = G * (math.sin(theta) - MU * math.cos(theta))
        v_sq = V_ENTRY**2 + 2 * G * (drop - MU * d_h)
        v_txt = f"{math.sqrt(v_sq):>7.2f}" if v_sq > 0 else "  stall"
        print(f"{cfg:>3} {d_h:>7.3f} {math.degrees(theta):>5.2f}° "
              f"{accel:>7.2f} {v_txt}")

    print("\nCurvature-induced normal acceleration (in g)")
    print(f"{'Module':<11} {'Rmin m':>7} {'@5 m/s':>7} {'@8 m/s':>7}")
    for name, r in MODULE_RMIN.items():
        print(f"{name:<11} {r:>7.3f} {25 / r / G:>7.2f} {64 / r / G:>7.2f}")


if __name__ == "__main__":
    main()
