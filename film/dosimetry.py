"""Chapter 44. Track-length response functions, depth bins and uncertainty."""

import csv

from layout import *
from results import tile, summary


root = Path("data/arc")
with (root / "comparison.csv").open() as file:
    runs = [{k: float(v) for k, v in row.items() if k != "case"} for row in csv.DictReader(file)]
runs.append(read(root / "validation.json"))
ref = runs[0]
depth = np.loadtxt(root / "WDT-depth.csv", delimiter=",", skiprows=1)
spectrum = np.loadtxt(root / "WDT-spectrum.csv.gz", delimiter=",", skiprows=1)
arc, nrt = ref["arc_dpa"], ref["nrt_dpa"]
arc_color, nrt_color = ivory, blue
linear = ref["linear90_dpa"]

titles44 = [
    "Vacancy–interstitial recombination in one cascade",
    "Neutron exposure of the plasma-facing tile",
    "Incident current and scalar fluence in tungsten",
    "Threshold sensitivity of the MT 444 estimate",
    "Displacement cross sections of natural tungsten",
    "Track-length estimator for displacement dose",
    "Accumulated displacement dose at constant loading",
    "Depth dependence of the corrected dose",
    "Contribution of the 14.1 MeV source line",
    "Reproducibility across independent neutron histories",
    "Uncertainty of the paired dose ratio",
    "Defect retention after irradiation",
]


def panel(rows):
    for i, (title, body) in enumerate(rows):
        y = 320 + 203 * i
        if i:
            rule(90, y - 66, 695)
        info(90, y, title, body, 43, 695)


def cursor(f, value, height):
    ln([f(value, 0), f(value, height)], silver, 2)


def error_bars(u):
    for m, (name, color, lower, upper) in enumerate(
        [("nrt", nrt_color, 2.624, 2.632), ("arc", arc_color, 0.415, 0.4166)]
    ):
        x0 = 410 + 748 * m

        def x(v):
            return x0 + 535 * (v - lower) / (upper - lower)

        tx(x0, 296, ["NRT-dpa", "arc-dpa"][m], 36, "m")
        for a in np.linspace(lower, upper, 5):
            ln([(x(a), 363), (x(a), 731)], "#37383a", 2)
            tx(x(a), 770, fmt(a, 3 + m), 23, "u", silver, "c")
        for i, row in enumerate(runs):
            y = 402 + 139 * i
            if not m:
                tx(92, y - 7, ["Reference", "Control", "Repeat"][i], 32, "m")
                tx(92, y + 38, fmt(row["histories"] / 1e6, 1) + " M histories", 25, "t", silver)
            val, err = row[name + "_dpa"], row[name + "_se"]
            for p in (-1, 1):
                q = x(val + p * err)
                ln([(q, y - 13), (q, y + 13)], color, 4)
            ln([(x(val - err), y), (x(val + err), y)], color, 5)
            dot(x(val), y, 11, ink, white, 4)
            tx(x(val), y + 43, f"{val:.6f} ± {err:.6f}", 24, "u", text, "c")
        # Follow the three intervals, leaving every estimate at its measured value.
        y = 402 + 278 * u
        dot(x0 - 57, y, 7, color)
        ln([(x0 - 42, y), (x0 - 21, y)], color, 3)
    tx(92, 871, "Repeat relative to reference", 31, "m", text)
    eq(565, 868, r"z=(D_3-D_1)/\sqrt{s_3^2+s_1^2}", 39, 550)
    for m, name in enumerate(["nrt", "arc"]):
        tx(
            1160 + m * 350,
            871,
            ["NRT", "arc"][m] + "    " + f"{runs[2][name+'_z_vs_WDT']:+.3f}",
            32,
            "u",
        )


def dose(j, u):
    start()
    top(43, small=True)
    tx(87, 184, titles44[j], 59, "m", white, limit=1740)
    foot = "OpenMC   /   14.1 MeV source   ·   1 MW/m² for 365 days   ·   Hypothetical exposure of a local baffle model"
    if j == 0:
        summary(0, u)
        panel(
            [
                (
                    "31 → 3 Frenkel pairs",
                    "Peak and residual counts in the LAMMPS trajectory at 300 K.",
                ),
                ("1,682.2 eV", "Initial kinetic energy of the tungsten atom in this simulation."),
                (
                    "10.392 ps",
                    "Observation time for the residual count. Defects may continue to migrate.",
                ),
            ]
        )
        foot = "LAMMPS   /   Wigner–Seitz analysis   ·   One cascade in body-centred cubic tungsten"
    elif j == 1:
        tile(u, 1, focus=0)
        panel(
            [
                (
                    "5 mm of natural tungsten",
                    "The exposed area is 50 cm². The tungsten volume is 25 cm³.",
                ),
                (
                    "14.1 MeV neutrons",
                    "Cosine-weighted incidence over the inward hemisphere. Neutrons may escape laterally.",
                ),
                (
                    r"$F=J t=1.396\times10^{21}\ \mathrm{cm}^{-2}",
                    "Incident neutrons per unit area over the reference year.",
                ),
            ]
        )
    elif j == 2:
        panel(
            [
                (
                    r"$\ell=h/\mu,\quad\mu=\cos\theta",
                    "Uncollided transit between parallel faces. The path length increases with angle.",
                ),
                (
                    r"$\bar\Phi=\frac{F}{h}\,\langle\sum_j w_j\ell_j\rangle",
                    "Sum over all neutron segments in tungsten, including scattered and secondary particles.",
                ),
                (
                    r"$\bar\Phi=2.804\times10^{21}\ \mathrm{cm}^{-2}",
                    "Mean scalar fluence in the finite tile. Each incident neutron contributes 1.004 cm of track on average.",
                ),
            ]
        )
        theta = 1.14 * (0.5 - 0.5 * cos(pi * u))
        rect(915, 392, 1808, 662, "#383d42")
        x = 1020
        dx = 270 * math.tan(theta)
        ln([(x, 286), (x, 731)], silver, 2)
        ln([(x - dx * 0.32, 305.6), (x, 392), (x + dx, 662), (x + dx * 1.22, 721.4)], blue, 3)
        ln([(x, 392), (x + dx, 662)], ivory, 5)
        for y in (392, 662):
            dot(x + (y - 392) * dx / 270, y, 8, white)
        tx(1738, 528, "5 mm", 32, "m", text, "r")
        tx(913, 809, f"θ = {math.degrees(theta):4.1f}°", 39, "u")
        tx(1807, 809, f"Path = {5/cos(theta):.2f} mm", 39, "u", white, "r")
        tx(913, 881, "Illustrative straight track between faces", 28, "t", silver)
    elif j == 3:
        panel(
            [
                (
                    "5,296.73 eV per source neutron",
                    "Mean damage energy deposited in W. The transport calculation is held fixed.",
                ),
                (
                    r"$D_{\rm lin}=\frac{0.8\, F \, \bar T_d}{2E_d\, n_{\rm W}\,h}",
                    "The number of tungsten atoms per unit area is the atomic density times the thickness.",
                ),
                ("1.040 → 1.337 dpa", "Threshold scaling factor   ·   90 / 70"),
            ]
        )
        f = drawline(
            960,
            381,
            805,
            355,
            (70, 90),
            (1.0, 1.4),
            range(70, 91, 5),
            np.linspace(1, 1.4, 5),
            "Threshold energy (eV)",
            "Linear estimate (dpa)",
            yyfmt=["1.0", "1.1", "1.2", "1.3", "1.4"],
        )
        x = np.linspace(70, 90, 140)
        path(f, x, linear * 90 / x, c=blue)
        ed = 90 - 20 * u
        val = linear * 90 / ed
        ln([f(ed, 1), f(ed, val)], ivory, 3)
        dot(*f(ed, val), 10, ivory)
        tx(960, 878, f"{ed:.1f} eV     {val:.4f} dpa", 32, "u")
        foot = "MT 444   /   Linear NRT conversion   ·   The threshold test uses the original transport data only."
    elif j == 4:
        panel(
            [
                (
                    "JEFF-3.3 DPA   /   MF 3",
                    "Natural tungsten. The NRT evaluation specifies a threshold of 70 eV.",
                ),
                (
                    "At 14.1 MeV",
                    "MT 901   ·   NRT      1,134.14 b~MT 900   ·   arc          175.45 b",
                ),
                (
                    "MT 444 at the same threshold",
                    "96,901.98 eV b divided by 175 eV gives 553.73 b. The two NRT responses already differ.",
                ),
            ]
        )
        f = drawline(
            977,
            378,
            807,
            375,
            (0, 14.1),
            (0, 1200),
            [0, 3, 6, 9, 12, 14.1],
            [0, 300, 600, 900, 1200],
            "Neutron energy (MeV)",
            "Displacement cross section (b)",
            ["0", "3", "6", "9", "12", "14.1"],
        )
        energy = spectrum[:-1, :2].mean(axis=1) / 1e6
        cursor(f, u * 14.1, 1200)
        # Sample the existing 2 keV midpoint grid for the display only.
        grid = np.linspace(0.001, 14.1, 870)
        for col, color, name, px in [(5, blue, "NRT", 975), (4, ivory, "arc", 1405)]:
            xs = spectrum[:-1, col]
            ln(np.array(f(grid, np.interp(grid, energy, xs))).T, color, 3)
            val = np.interp(u * 14.1, energy, xs)
            dot(*f(u * 14.1, val), 8, color, ink, 2)
            legend(px, 899, name + "    " + fmt(val, 1) + " b", color)
        foot = "Plompen et al.   /   Eur. Phys. J. A 56, 181 (2020)   ·   JEFF-3.3 DPA   ·   1 barn = 10⁻²⁴ cm²"
    elif j == 5:
        tile(u, 0, focus=0)
        panel(
            [
                (
                    r"$S_m=\langle\sum_{j\in{\rm W}}w_j\,\ell_j\,\sigma_{d,m}(E_j)\rangle",
                    "Track weight × path length × microscopic displacement cross section for model m.",
                ),
                ("Mean score per source neutron", "NRT      941.249 b cm~arc        148.900 b cm"),
                (
                    r"$D_m=10^{-24}\,(F/h)\,S_m",
                    "The factor converts barns to square centimetres. The response already accounts for recoil production.",
                ),
            ]
        )
    elif j == 6:
        panel(
            [
                ("2.627918 ± 0.001697 dpa", "NRT   ·   JEFF-3.3, MT 901"),
                ("0.415722 ± 0.000271 dpa", "arc   ·   JEFF-3.3, MT 900"),
                (
                    r"$1-D_{\rm arc}/D_{\rm NRT}=84.18\%",
                    "Relative reduction in predicted displacements for the matched responses.",
                ),
            ]
        )
        f = drawline(
            953,
            378,
            815,
            385,
            (0, 365),
            (0, 3),
            [0, 90, 180, 270, 365],
            [0, 1, 2, 3],
            "Exposure time (days)",
            "Volume-averaged dose (dpa)",
        )
        cursor(f, u * 365, 3)
        for value, color, name, px in [(nrt, blue, "NRT", 954), (arc, ivory, "arc", 1404)]:
            ln([f(0, 0), f(365, value)], "#45494b", 3)
            ln([f(0, 0), f(365 * u, value * u)], color, 6)
            dot(*f(365 * u, value * u), 9, color)
            legend(px, 899, name + "    " + fmt(value * u, 3) + " dpa", color)
        foot = "WDT   /   Annual values at left   ·   One standard error from 60 batches   ·   Constant source and unchanged material"
    elif j == 7:
        panel(
            [
                (
                    "20 layers of 0.25 mm",
                    "Equal volumes, measured from the plasma-facing surface towards the graphite contact.",
                ),
                (
                    "0.516 → 0.342 dpa",
                    "First and last layer averages under the same incident loading.",
                ),
                (
                    r"$\bar D_{\rm arc}=\frac{1}{20}\sum_{i=1}^{20}D_i",
                    "The mean over all layers is 0.415722 dpa. The horizontal line marks this average.",
                ),
            ]
        )
        f = drawline(
            968,
            385,
            815,
            387,
            (0, 5),
            (0, 0.6),
            range(6),
            [0, 0.2, 0.4, 0.6],
            "Depth in W (mm)",
            "arc-dpa per layer",
            yyfmt=["0", "0.2", "0.4", "0.6"],
        )
        idx = min(int(20 * u), 19)
        for i, row in enumerate(depth):
            x, y = f(row[0], row[2])
            w, z = f(row[1], 0)
            rect(x + 2, y, w - 2, z, ivory if i == idx else iron)
        ln([f(0, arc), f(5, arc)], white, 2)
        cursor(f, 5 * u, 0.6)
        lo, hi, val, err = depth[idx, :4]
        tx(968, 900, f"{lo:.2f}–{hi:.2f} mm    {val:.5f} ± {err:.5f} dpa", 29, "u")
        foot = "OpenMC   /   Mesh tally in the tungsten cell   ·   The vertical marker selects a layer, with no interpolation between layer means."
    elif j == 8:
        panel(
            [
                (
                    "7,057 neutron energy bins",
                    "A separate flux tally resolves a 1 eV window centred on the source energy.",
                ),
                (
                    "82.07% of the arc dose",
                    "Contribution from that window. All other energies contribute the remaining 17.93%.",
                ),
                (
                    r"$D_m\simeq 10^{-24}\sum_g\Phi_g\,\sigma_{d,m}(E_g)",
                    "Use the scalar fluence in each bin and evaluate the response at its midpoint.",
                ),
            ]
        )
        f = drawline(
            960,
            382,
            820,
            362,
            (0, 14.1),
            (0, 20),
            [0, 3, 6, 9, 12, 14.1],
            [0, 5, 10, 15, 20],
            "Neutron energy (MeV)",
            "Cumulative arc dose outside the source window (%)",
            ["0", "3", "6", "9", "12", "14.1"],
        )
        energy = spectrum[:-2, 1] / 1e6
        share = 100 * np.cumsum(spectrum[:-2, 6]) / arc
        grid = np.linspace(0, 14.1, 820)
        ln(np.array(f(grid, np.interp(grid, energy, share))).T, blue, 4)
        cursor(f, 14.1 * u, 20)
        dot(*f(14.1 * u, np.interp(14.1 * u, energy, share)), 8, white)
        w = ref["arc_source_fraction"] * 820
        rect(960, 862, 1780, 872, blue)
        rect(960, 862, 960 + w, 872, ivory)
        tx(960, 906, "Source window     82.07%", 26, "m", ivory)
        tx(1780, 906, "Other energies     17.93%", 26, "m", blue, "r")
        foot = "Midpoint quadrature minus direct score   /   Reference run     ·     NRT   −0.28 ppm     ·     arc   −0.88 ppm"
    elif j == 9:
        error_bars(u)
        foot = "OpenMC   /   60 batches per run   ·   Bars represent ±1 standard error of the mean   ·   Nuclear data and model uncertainty excluded"
    elif j == 10:
        panel(
            [
                (
                    r"$A=D_{\rm arc},\quad B=D_{\rm NRT}",
                    "Both scores use the same neutron histories. Their sampling errors are correlated.",
                ),
                (
                    r"$s_{AB}=\frac{s^2_{A+B}-s^2_A-s^2_B}{2}",
                    "A third tally scores the sum of the responses in each batch.",
                ),
                (
                    r"$s_R^2\simeq\frac{s_A^2+R^2s_B^2-2R\,s_{AB}}{B^2}",
                    "First-order propagation for the ratio R = A / B. All variances refer to estimated means.",
                ),
            ]
        )
        sa, sb = ref["arc_se"], ref["nrt_se"]
        with np.load(root / "WDT.npz") as rec:
            total, squares = rec["sum"][0]
        var_sum = (squares / 60 - (total / 60) ** 2) / 59 * (ref["crossings_per_cm2"] * 2e-24) ** 2
        rho = (var_sum - sa**2 - sb**2) / (2 * sa * sb)
        f = drawline(
            996,
            362,
            767,
            377,
            (-1.2, 1.2),
            (-1.2, 1.2),
            [-1, 0, 1],
            [-1, 0, 1],
            "NRT deviation (standard errors)",
            "arc deviation (standard errors)",
        )
        ln([f(-1.2, 0), f(1.2, 0)], muted, 2)
        ln([f(0, -1.2), f(0, 1.2)], muted, 2)
        t = np.linspace(0, 2 * pi, 300)

        def ellipse(t):
            return f(np.cos(t), rho * np.cos(t) + np.sqrt(1 - rho**2) * np.sin(t))

        ln(np.array(ellipse(t)).T, ivory, 4)
        dot(*ellipse(2 * pi * u), 9, white)
        tx(
            955,
            890,
            f'ρ = {rho:.4f}      R = {ref["arc_to_nrt"]:.6f} ± {ref["ratio_se"]:.6f}',
            28,
            "u",
        )
        foot = "Covariance ellipse   /   Unit Mahalanobis distance   ·   The moving marker follows the ellipse. Each axis uses its own standard error."
    else:
        summary(2, u)
        panel(
            [
                (
                    "2.628 NRT-dpa",
                    "0.416 arc-dpa for the same one-year exposure in natural tungsten.",
                ),
                (
                    "Defect retention",
                    "Migration, clustering and absorption at sinks depend on temperature and time.",
                ),
                (
                    "Baffle lifetime",
                    "A material property limit and irradiation tests under representative conditions are required.",
                ),
            ]
        )
        foot = "Wendelstein 7-X   /   Geometric reference   ·   The assumed D–T neutron exposure is hypothetical."
    footer(43, foot)
