# MODULAR FLOW — Modular Waterslide System (Onshape)

![Configuration 4 assembly](images/config-4-assembly.png)

A family of interchangeable open-trough waterslide modules designed in **Onshape**. Every module shares one rider-contact cross-section, so the same parts can be assembled into four different slide layouts. The project centers on **curvature-controlled surface modeling** (Bridging Curve with Match Curvature, swept paths, zebra stripes, Connection Analysis) and on connecting the measured CAD geometry to rider speed and acceleration calculations.

**Live CAD:** [Onshape document](https://cad.onshape.com/documents/cb7f22f9d983f2c989b94fb8/w/ef650c36de671ecc868c16ab/e/5f8938ace6ac3f88769077ea)
**Course:** EML4535 Mechanical Computer Aided Design, Florida International University (Oct 2026)

---

## My role

This was a group course project. My part:

- **CAD:** the rest of the module family, built from the shared trough profile, and the four assemblies in Onshape
- **Curvature work:** Bridging Curve/Match Curvature reconstruction, zebra-stripe and Connection Analysis inspections
- **Engineering calculations:** incline, energy-based and friction-adjusted exit speeds, and curvature acceleration ([handwritten pages](calculations/handwritten/))

A teammate modeled the initial module. I used its trough profile as the base for every other module so the cross-sections would stay consistent. The same teammate developed the flanged joint and fastener concept: the bolt, washer and EPDM gasket stack, and the general tolerance spec.

## Design requirements

| Aspect | Criterion | How it was addressed |
|---|---|---|
| Continuity | Position, tangent and curvature at rider-contact seams | Shared cross-section, curvature-matched path construction, zebra-stripe and Connection Analysis checks |
| Speed | 8.0 m/s reference exit speed for comparison | Energy-based exit speed for every configuration |
| Start motion | Rider keeps moving from entry | 2.5 m/s entry-speed assumption, overall downhill progression |
| Turn / dip dynamics | Curvature-induced acceleration | Measured minimum path radii; a_n evaluated at 5 and 8 m/s |
| Modularity | Repeatable, removable, aligned joints | Common profile, end flanges with clearance holes, gasket |

Structural supports were outside the project scope.

## Module family

All modules reuse one U-shaped trough: about **889 mm** interior width, a curved floor of radius about **448 mm**, and a rolled lip of radius about **50 mm**. The profile is brought into each Part Studio with **Derived**, so module inlets and outlets always match. Straight modules are extruded, and curved modules are **swept** along their paths.

| Module | Measured geometry | Role |
|---|---|---|
| Entrance / Exit | ≈1,513 mm, same part used for both | Transition into and out of the ride |
| Straight | 4,000 mm | Linear connector |
| Double dip | 3,253 mm vertical fall, R_min ≈ 1.98 m | Vertical variation |
| S-bend | ≈5,143 × 12,432 mm plan offset, R_min ≈ 5.88 m | Lateral direction change |
| Angled ramp | R_min ≈ 1.74 m | Joins different slope regions |
| Angled-up transition | R_min ≈ 2.37 m | Changes the longitudinal profile |

<p>
<img src="images/double-dip-module-measure.png" width="58%">
<img src="images/s-bend-module-plan.png" width="38%">
</p>

## Curvature-controlled modeling

The original S-bend path was replaced with a **Bridging Curve** set to **Match curvature** at both ends against straight references. The trough was then re-swept along the new path, so the bend blends into the adjacent straight geometry with matched curvature at its ends instead of an abrupt change.

<p>
<img src="images/bridging-curve-match-curvature.png" width="40%">
<img src="images/s-bend-updated-sweep.png" width="33%">
</p>

Other features used: Sketch, Extrude, Boolean, Transform, Mate connectors, Fastened mates and Measure.

## Four configurations from one part family

| Config | End-to-end chord (m) | Vertical drop (m) | Equivalent chord angle |
|---|---|---|---|
| 1 | 21.204 | 2.637 | 7.1° |
| 2 | 22.749 | 6.507 | 16.6° |
| 3 | 20.025 | 4.582 | 13.2° |
| 4 | 24.927 | 5.267 | 12.2° |

The chords are straight-line distances between the entrance and exit points. The rider actually travels a longer, curved path.

| | |
|---|---|
| ![Config 1](images/config-1-assembly.png) Config 1 — gentle, mostly straight | ![Config 2](images/config-2-assembly.png) Config 2 — double-dip dominant |
| ![Config 3](images/config-3-assembly.png) Config 3 — short drop, then gradual descent | ![Config 4](images/config-4-assembly.png) Config 4 — lateral routing and a large fall |

## Continuity evaluation (G0 / G1 / G2)

- **Curvature combs and minimum-radius checks** on the path curves, used to find tight or abruptly changing regions
- **Zebra stripes** on all four assembled layouts, as a qualitative check of reflection continuity across module transitions
- **Connection Analysis** on adjacent rider-contact faces

![Connection Analysis](images/connection-analysis-seam.png)

| | |
|---|---|
| ![Zebra 1](images/config-1-zebra.png) | ![Zebra 2](images/config-2-zebra.png) |
| ![Zebra 3](images/config-3-zebra.png) | ![Zebra 4](images/config-4-zebra.png) |

**Result:** The zebra stripes follow the trough contours and carry across many module transitions. On the inspected seam, Connection Analysis classified most of the edge as **G1**, with only a **localized G2 segment**. See the limitations section below.

## Rider dynamics

Using the measured drops, ideal exit speed comes from energy conservation, v = √(v₀² + 2gH), and curvature loading from aₙ = v²/R.

| Config | Drop H (m) | Exit speed, v₀ = 0 | Exit speed, v₀ = 2.5 m/s | Energy to dissipate for ≤ 8 m/s (J/kg) |
|---|---|---|---|---|
| 1 | 2.637 | 7.19 m/s | 7.61 m/s | 0.0 |
| 2 | 6.507 | 11.30 m/s | 11.57 m/s | 35.0 |
| 3 | 4.582 | 9.48 m/s | 9.81 m/s | 16.1 |
| 4 | 5.267 | 10.17 m/s | 10.47 m/s | 22.8 |

| Module | R_min (m) | aₙ at 5 m/s | aₙ at 8 m/s |
|---|---|---|---|
| Double dip | 1.980 | 1.29 g | 3.29 g |
| S-bend | 5.877 | 0.43 g | 1.11 g |
| Angled | 1.735 | 1.47 g | 3.76 g |
| Angled-up | 2.367 | 1.08 g | 2.76 g |

**With friction.** Treating each layout as one equivalent straight incline with μ = 0.10 gives v = √(v₀² + 2g(H − μD_h)):

| Config | Horizontal run D_h (m) | Incline θ | Net acceleration | Exit speed |
|---|---|---|---|---|
| 1 | 21.039 | 7.14° | 0.25 m/s² | 4.09 m/s |
| 2 | 21.799 | 16.62° | 1.87 m/s² | 9.55 m/s |
| 3 | 19.494 | 13.23° | 1.29 m/s² | 7.61 m/s |
| 4 | 24.364 | 12.20° | 1.11 m/s² | 7.86 m/s |

Once friction is included, Configurations 3 and 4 land just under the 8 m/s reference. Configuration 2 is still fast at about 9.6 m/s, and Configuration 1 is slow. Its net acceleration of only 0.25 m/s² makes it the layout most at risk of stalling if friction turns out higher than assumed.

The S-bend's large radius keeps its loads low. The double-dip and angled modules are the tightest transitions, reaching about 3.3–3.8 g if a rider enters them at 8 m/s.

Reproduce the tables with:

```bash
python calculations/rider_dynamics.py
```

The original hand derivations, with worked examples for Slide 1 and the S-bend, are in [`calculations/handwritten/`](calculations/handwritten/).

## Limitations and next steps

- **G2 was not verified at every joint.** Connection Analysis showed mostly G1 on the inspected seam, with G2 only in a localized region. Zebra stripes are a visual check, not a measurement. Next step: run Connection Analysis on every module-to-module seam, and rebuild the seams that fall short with curvature-matched transitions.
- **The speed model is simplified.** The friction case collapses each curved layout into one straight incline, with an assumed μ = 0.10 and no water-film drag. Next step: integrate v(s) along the actual swept paths, and test how sensitive the results are to μ, especially for Configuration 1, which has the least margin against stalling.
- **Acceleration figures use assumed local speeds** of 5 and 8 m/s, not speeds computed along each path.
- **Joint hardware length (teammate's design):** A stack-up estimate gives a required bolt length of about 58 mm, about 7.5 mm longer than the 2-inch (50.8 mm) bolt that was selected. A longer bolt would be needed before fabrication.
- **No support structure** was modeled, as directed by the assignment.

## Tools

Onshape (Part Studios, Derived, Sweep, Bridging Curve, Curve/Surface Analysis, Zebra stripes, Connection Analysis, Assemblies, Measure) and Python for the calculation checks.
