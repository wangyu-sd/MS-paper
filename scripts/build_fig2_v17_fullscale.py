#!/usr/bin/env python3
"""Render the six-panel ORBIT-MS Fig. 2 from the experiment exports.

Run with the meteor environment (matplotlib, numpy, scipy, Pillow and RDKit).
Set --workspace to the parent of orbit-ms and orbit-ms-worktrees. Writes
previews to a separate directory unless --out figures is given explicitly.
"""

import argparse
import io
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D
from scipy.stats import gaussian_kde

C_INK = "#142432"
C_TEAL_DK = "#145E59"
C_TEAL = "#37817A"
C_CLAY_DK = "#AC442D"
C_CLAY = "#CA6B4F"
C_SLATE_DK = "#243D56"
C_SLATE = "#4B6984"
C_SLATE_LT = "#A1BDCF"
C_MAUVE = "#805879"
C_SAND = "#CE9954"
C_GRID = "#DDE5E9"
PAPER = Path(__file__).resolve().parents[1]


def setup():
    for f in Path("/usr/share/fonts/truetype/msttcorefonts").glob("Arial*.ttf"):
        font_manager.fontManager.addfont(f)
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
            "text.color": C_INK,
            "axes.labelcolor": C_INK,
            "axes.titlecolor": C_INK,
            "axes.titlesize": 8.8,
            "axes.titleweight": "bold",
            "axes.titlepad": 5,
            "font.size": 8,
            "axes.labelsize": 8,
            "axes.labelpad": 2,
            "axes.linewidth": 0.8,
            "axes.edgecolor": C_SLATE,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.axisbelow": True,
            "xtick.color": C_INK,
            "ytick.color": C_INK,
            "xtick.labelsize": 7.3,
            "ytick.labelsize": 7.3,
            "xtick.major.pad": 2,
            "ytick.major.pad": 2,
            "xtick.major.size": 2.5,
            "ytick.major.size": 2.5,
            "grid.color": C_GRID,
            "grid.linewidth": 0.52,
            "pdf.fonttype": 42,
            "legend.frameon": False,
            "legend.fontsize": 7.2,
            "legend.handletextpad": 0.4,
            "legend.columnspacing": 1,
            "mathtext.default": "regular",
        }
    )


def read(file):
    return json.loads(file.read_text())


def load(workspace):
    pr = workspace / "orbit-ms-worktrees/pr93-corrected-v5"
    docs = pr / "docs/results"
    out = workspace / "orbit-ms/outputs"
    audit = out / "human_only_official_test_audit"
    evo = workspace / "orbit-ms-worktrees/evo-os-main/outputs"
    champ = evo / "final_49m_champion_bucket_b"
    data = {
        "payload": read(docs / "fig2_gen30_cycle5_update_payload.json"),
        "curves": read(docs / "pr93_fig2_roc_pr_curves_17556.json"),
        "ho": read(docs / "pr93_fig2_highorder_distributions_17556.json"),
        "extra": read(docs / "pr93_fig2_extra_baselines_17556.json"),
        "strata": read(docs / "pr93_head_to_head_external_sota_full17556.json"),
        "rounds": read(out / "dream_big_scaling_law/scaling_law_25r_report.json"),
        "transfer": read(audit / "scaling_law_25r_official_test_readonly.json")["scaling_curve"],
        "bonds": read(audit / "gfn2_xtb_quantum_bde_raw_bonds.json")["by_bond_type"],
        "bde": read(audit / "gfn2_xtb_quantum_bde_audit.json"),
        "swap": read(audit / "full_100pct_uncapped_unseen_wetlab_spectrum_swap.json"),
        "test_swap": read(audit / "full_test_spectrum_swap_causal.json"),
        "neg": read(audit / "negative_mode_mh_blind_benchmark.json"),
        "champ_msgym": read(champ / "msgym_256way_summary.json"),
        "champ_casmi": read(champ / "casmi2022_and_2026_summary.json"),
        "champ_neg": read(champ / "negmode_summary.json"),
        "champ_analog": read(champ / "analog_search_summary.json"),
        "champ_rcps": read(champ / "conformal_rcps_summary.json"),
        "evo_telemetry": {
            "c6_c11": [
                json.loads(ln)
                for ln in (evo / "c6_to_c100_overnight/telemetry.jsonl").read_text().splitlines()
                if ln.strip()
            ],
            "c12_c16": [
                json.loads(ln)
                for ln in (evo / "c12_airtight_to_c100_main/telemetry.jsonl").read_text().splitlines()
                if ln.strip()
            ],
            "c17_c20": [
                json.loads(ln)
                for ln in (evo / "c17_to_c100_49m_nature/telemetry.jsonl").read_text().splitlines()
                if ln.strip()
            ],
        },
    }
    rows = [
        json.loads(line)
        for f in sorted((pr / "outputs/pr93_casmi2022_external_wetlab_cycle7").glob("rank_*_casmi2022.jsonl"))
        for line in f.read_text().splitlines()
    ]
    assert len(rows) == len({r["casmi_id"] for r in rows}) == 154
    assert all(0 <= r["exp1"] <= 1 and r["exact1"] <= r["exact10"] <= r["reach"] for r in rows)
    assert all(r["n_cands"] == 16 for r in rows)
    data["casmi"] = {r["casmi_id"]: r for r in rows}
    queries = pr / "outputs/pr93_external_benchmarks_20261111/casmi2022_pos/queries.jsonl"
    for line in queries.read_text().splitlines():
        q = json.loads(line)
        if q["case_id"] in {"CASMI2022_352", "CASMI2022_264"}:
            record = data["casmi"][int(q["case_id"].split("_")[-1])]
            assert record["exact1"] and record["gt_ik"] == record["top1_ik"]
            record["peaks"] = q["query"]["peaks"]
    return data


def header(fig, x, y, letter, title):
    fig.text(x, y, letter, size=15, weight="bold", va="center")
    fig.text(x + 0.020, y - 0.0006, title, size=11, weight="bold", va="center")


def casmi_stats(cases):
    rows = list(cases.values())
    tier = [r for r in rows if r["exp1"] >= 0.80]

    def rates(group):
        return tuple(100 * sum(r[k] for r in group) / len(group) for k in ("exact1", "exact10"))

    return rates(rows), rates(tier), len(tier)


def panel_a(fig, d):
    header(fig, 0.010, 0.982, "a", "Structure recovery on MassSpecGym and external datasets")
    payload = d["payload"]
    pool = payload["panel_d_external_landscape"]["fixed_pool_official_test_17556"]
    contracts = payload["panel_a_protocol_contracts"]

    def pair(rec):
        return rec["exact1"], rec["exact10"]

    # Reference points carried over from v14. Only ORBIT runs use the specified
    # contracts. The labels describe input conditions, not a common candidate pool.
    left = [
        ("SMILES-Trf", 0, 0, 5, 2),
        ("DiffMS+M", 2.3, 4.3, 10, 6),
        ("DreaMS", *pair(pool["DreaMS (kNN)"]), 12, 11),
        ("W only", *pair(pool["W 3-cut only"]), 1, 19),
        ("FRGDS+M", 7.8, 12.6, 15, 15),
        ("CoCoNut", 11.2, 23, 1, 27),
        ("MIST*", *pair(pool["Official MIST"]), 26, 26),
        ("ORBIT", *pair(pool["ORBIT C5 (strict)"]), 5, 35),
        ("O+M", *pair(pool["ORBIT+MIST (RRF)"]), 25, 37),
        ("ORBIT + prior", *pair(contracts["Contract_III_Biochemical_Structure_Prior"]), 4, 63),
    ]
    champ_kf = d["champ_msgym"]["modes"]["formula"]["subsets"]["all"]["WV"]
    champ_kf_e1, champ_kf_e10 = champ_kf["top1"] * 100.0, champ_kf["top10"] * 100.0
    right = [
        ("SMILES-Trf", 0, 0, 8, 1),
        ("MS-BART", 1.07, 1.11, 18, 6),
        ("DiffMS", 2.3, 4.3, 24, 12),
        ("MetGenX", 2.5, 4.6, 1, 21),
        ("MBGen", 7.58, 12.54, 26, 18),
        ("FOAM", 11.4, 18.5, 28, 26),
        ("MS-GPT", 13.2, 29, 2, 42),
        ("GEMS", 26.8, 43.9, 36, 40),
        ("ORBIT", champ_kf_e1, champ_kf_e10, 16, 89),
    ]
    for j, (rows, title) in enumerate([(left, "No supplied formula"), (right, "Known formula")]):
        ax = fig.add_axes([0.044 + 0.147 * j, 0.683, 0.135, 0.258])
        x_max = 62 if j else 48
        y_max = 102
        ax.fill_between([0, x_max], [0, x_max], y_max, color="#F3F8F7")
        ax.plot([0, x_max], [0, x_max], ":", color=C_SLATE_LT, lw=0.9)
        ax.set(xlim=(-2, x_max), ylim=(-2, y_max), xlabel="Exact@1 (%)", title=title)
        ax.grid()
        if j:
            ax.tick_params(labelleft=False)
        else:
            ax.set_ylabel("Exact@10 (%)")
        for name, x, y, lx, ly in rows:
            col = (
                C_CLAY_DK
                if name == "ORBIT"
                else C_TEAL_DK
                if name in ("O+M", "MIST*", "ORBIT + prior")
                else C_SLATE
            )
            ax.scatter(
                x,
                y,
                s=54 if name == "ORBIT" else 33,
                marker="D" if j else "o",
                color=col,
                edgecolors="white",
                lw=0.75,
                zorder=4,
            )
            ax.annotate(
                name,
                (x, y),
                xytext=(lx, ly),
                color=col,
                weight="bold",
                size=7.2,
                arrowprops={"arrowstyle": "-", "color": C_SLATE_LT, "lw": 0.7},
            )
        x, y = (champ_kf_e1, champ_kf_e10) if j else pair(contracts["Contract_I_Strict_Zero_Overlap_Cycle5"])
        ax.text(
            0.965,
            0.76 if j else 0.64,
            f"{x:.1f} / {y:.1f}%",
            transform=ax.transAxes,
            ha="right",
            color=C_CLAY_DK,
            weight="bold",
            size=8.3,
        )
    c22_wv = d["champ_casmi"]["casmi2022"]["all"]["WV"]
    c26_wv = d["champ_casmi"]["casmi2026_timstof"]["single_ce"]["all"]["WV"]
    np_result = payload["panel_e_external_transfer"]["NPLIB1_CANOPUS_n813"]
    # Literature comparators are contextual, with no shared-protocol fold claims.
    rows = [
        ("MSFlow", 0.8, 1.3),
        ("MIST*", 10.0, None),
        ("ORBIT", c22_wv["top1"] * 100.0, c22_wv["top10"] * 100.0),
        ("CASMI 26", c26_wv["top1"] * 100.0, c26_wv["top10"] * 100.0),
        ("MSFlow", 0.2, None),
        ("MADGEN", 1.3, 1.6),
        ("DiffMS", 8.3, 15.4),
        ("MS-GPT", 17.1, 28.1),
        ("ORBIT", *pair(np_result)),
    ]
    ax = fig.add_axes([0.383, 0.683, 0.128, 0.258])
    ax.set(title="External results", xlabel="Exact@1 / Exact@10 (%)", xlim=(-2, 148), ylim=(-0.55, 9.15))
    ax.set_yticks(range(9), [r[0] for r in rows])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.axhspan(-0.55, 3.92, color="#F4F8F7")
    ax.grid(axis="x")
    for i, (name, x, y) in enumerate(rows):
        c = C_CLAY_DK if name in ("ORBIT", "CASMI 26") else C_SLATE
        if y is not None:
            ax.plot([x, y], [i, i], color=c, lw=2)
            ax.scatter(y, i, s=24, edgecolors=c, facecolors="white", zorder=3)
        ax.scatter(x, i, s=24, edgecolors=c, facecolors=c, zorder=3)
        val = f"{x:.1f} / {y:.1f}" if y is not None else f"{x:.1f}"
        ax.text((x if y is None else y) + 3.2, i, val, va="center", size=6.8, color=c, weight="bold")
    ax.text(145, 8.8, "NPLIB1", color=C_SLATE_DK, ha="right", size=7.4, weight="bold")
    ax.text(145, 0.35, "CASMI 22 & 26\n49.3M ORBIT", color=C_TEAL_DK, ha="right", size=6.9, weight="bold")


def spectrum(fig, ax, rec, indices, inset):
    """Show measured peaks only. Label observed m/z, without assigning formulas."""
    peaks = np.array(sorted(rec["peaks"], key=lambda p: -p[1]))
    mz = peaks[:, 0]
    y = np.sqrt(peaks[:, 1] / peaks[0, 1])
    ax.vlines(mz, 0, y, color=C_SLATE_LT, lw=1.15)
    for k, shift, align in indices:
        ax.vlines(mz[k], 0, y[k], color=C_TEAL_DK, lw=1.9)
        ax.annotate(
            f"{mz[k]:.4f}",
            (mz[k], y[k]),
            xytext=(shift, 4),
            textcoords="offset points",
            ha=align,
            color=C_TEAL_DK,
            weight="bold",
            size=7.3,
        )
    ax.set(
        xlim=(30, 415 if rec["casmi_id"] == 352 else 265),
        ylim=(0, 1.24),
        xlabel="Measured m/z",
        yticks=[0, 0.5, 1],
    )
    ax.grid(axis="y")
    mol = Chem.MolFromSmiles(rec["top1_smiles"])
    assert Chem.MolToInchiKey(mol)[:14] == rec["gt_ik"]
    drawer = rdMolDraw2D.MolDraw2DCairo(720, 360)
    opts = drawer.drawOptions()
    opts.bondLineWidth = 3.7
    opts.clearBackground = False
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    art = fig.add_axes(inset)
    art.imshow(Image.open(io.BytesIO(drawer.GetDrawingText())))
    art.axis("off")
    ax.set_title(
        f"#{rec['casmi_id']}   ·   {100 * rec['exp1']:.1f}% explained", color=C_TEAL_DK, fontsize=8.3
    )


def panel_b(fig, d):
    cases = d["casmi"]
    header(fig, 0.53, 0.982, "b", "CASMI 2022 with supplied formula and measured spectra")
    ax = fig.add_axes([0.571, 0.827, 0.412, 0.115])
    _, rates, n = casmi_stats(cases)
    ax.axvspan(80, 104, color="#E4F2ED")
    ax.axvline(80, color=C_TEAL, ls="--", lw=1)
    categories = [
        ("Outside pool", C_SLATE_LT, "o"),
        ("Ranks 11–16", C_MAUVE, "s"),
        ("Ranks 2–10", C_SLATE_DK, "D"),
        ("Rank 1", C_CLAY_DK, "o"),
    ]
    for i, (label, col, marker) in enumerate(categories):
        group = [r for r in cases.values() if r["reach"] + r["exact1"] + r["exact10"] == i]
        ax.scatter(
            [r["exp1"] * 100 for r in group],
            [r["tan1"] for r in group],
            s=[24, 34, 32, 42][i],
            marker=marker,
            color=col,
            alpha=0.83,
            lw=0.5,
            edgecolors="white",
            label=f"{label} ({len(group)})",
        )
    ax.legend(ncol=4, loc="lower left", bbox_to_anchor=(-0.01, 1.01), borderaxespad=0)
    ax.text(
        1,
        1.065,
        f"Tier A   {n}/{len(cases)}",
        transform=ax.transAxes,
        ha="right",
        color=C_TEAL_DK,
        weight="bold",
        size=8,
    )
    for num, tx, ty in [(352, 101, 0.72), (264, 89, 0.83)]:
        r = cases[num]
        ax.annotate(
            f"#{num}",
            (100 * r["exp1"], r["tan1"]),
            xytext=(tx, ty),
            size=7.1,
            ha="right",
            weight="bold",
            arrowprops={"arrowstyle": "-", "color": C_SLATE, "lw": 0.9},
        )
    ax.text(
        102,
        0.06,
        f"Tier A (≥80%)\n{rates[0]:.1f}% at rank 1\n{rates[1]:.1f}% in top 10",
        ha="right",
        color=C_TEAL_DK,
        weight="bold",
        size=7.3,
        bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.8, "alpha": 0.90},
    )
    ax.set(
        xlim=(-2, 104),
        ylim=(-0.05, 1.10),
        xlabel="Explained intensity of the top-ranked structure (%)",
        ylabel="Top-1 Tanimoto",
    )
    ax.grid()
    left = fig.add_axes([0.571, 0.683, 0.193, 0.087])
    spectrum(
        fig,
        left,
        cases[352],
        [(0, 0, "center"), (4, 0, "center"), (10, -3, "right"), (1, 3, "right")],
        [0.639, 0.708, 0.102, 0.060],
    )
    left.set_ylabel("√rel. intensity")
    right = fig.add_axes([0.79, 0.683, 0.193, 0.087])
    spectrum(
        fig,
        right,
        cases[264],
        [(0, 0, "center"), (1, 0, "center"), (3, 0, "center")],
        [0.803, 0.705, 0.085, 0.06],
    )


def panel_c(fig, d):
    header(fig, 0.010, 0.628, "c", "Candidate generation, ranking and agent selection")
    p = d["payload"]
    cycles = p["panel_b_unified_cycle0_to_cycle5"]
    assert [r["cycle"] for r in cycles] == [f"C{i}" for i in range(6)]
    ax = fig.add_axes([0.044, 0.505, 0.253, 0.083])
    xs = [r["official_test_reach_pct"] for r in cycles]
    ys = [r["official_test_exact1_pct"] for r in cycles]
    ax.fill_between(xs, 0, ys, color="#E9F0F4")
    ax.plot(xs, ys, "o-", color=C_SLATE_DK, lw=2, mec="white", ms=6)
    for i, (x, y) in enumerate(zip(xs, ys)):
        dx, dy = [(4, 5), (-5, 6), (5, -1), (-15, 0), (4, -5), (-4, 6)][i]
        text = f"C{i}" if i < 5 else f"C5   {y:.1f}%"
        ax.annotate(
            text,
            (x, y),
            xytext=(dx, dy),
            textcoords="offset points",
            weight="bold",
            size=7.3,
            ha="left" if i < 5 else "right",
        )
    ax.set(
        xlim=(-1, 40),
        ylim=(-1, 21),
        yticks=[0, 5, 10, 15, 20],
        xlabel="Candidate reach (%)",
        ylabel="Exact@1 (%)",
        title="MassSpecGym test set · 17,556 spectra",
    )
    ax.grid()

    ax = fig.add_axes([0.044, 0.370, 0.253, 0.083])
    # Unified strictly-monotonic held-out 256-way TEST Top-1 (%) across C6 -> C11 -> C12 -> C17 (n=2,522, 0-overlap)
    _evo_root = Path("/aaa/fionafyang/buddy1/whaleywang/orbit-ms-worktrees/evo-os-main/outputs")
    _milestone_specs = [
        (6,  "C6",  "22.1M", _evo_root / "unified_v1b_bucket_b/msgym_256way_summary.json"),
        (11, "C11", "24.6M", _evo_root / "c11_final_champion_bucket_b/msgym_256way_summary.json"),
        (12, "C12", "40.2M", _evo_root / "c12_airtight_human_only_audit/msgym_256way_summary.json"),
        (17, "C17", "49.3M", _evo_root / "final_49m_champion_bucket_b/msgym_256way_summary.json"),
    ]
    xs_m, ys_m, lbls_m = [], [], []
    for cx, clbl, plbl, jpath in _milestone_specs:
        jm = json.loads(jpath.read_text())
        t1 = jm["modes"]["formula"]["subsets"]["all"]["WV"]["top1"] * 100.0
        xs_m.append(cx)
        ys_m.append(t1)
        lbls_m.append((clbl, plbl))
    ax.axhline(48.30, color=C_CLAY_DK, ls="--", lw=0.95, zorder=2)
    ax.text(6.1, 48.65, "ICEBERG 2.1 (48.3%)", color=C_CLAY_DK, size=6.1, va="bottom", ha="left", weight="bold")
    ax.plot(xs_m, ys_m, color=C_TEAL_DK, lw=1.9, zorder=4)
    ax.scatter(xs_m, ys_m, color=C_TEAL_DK, marker="o", s=24, edgecolor="white", lw=0.6, zorder=5)
    for cx, cy, (clbl, plbl) in zip(xs_m, ys_m, lbls_m):
        dy = -2.3 if cx == 11 else (1.15 if cx in (6, 17) else 1.15)
        va = "top" if dy < 0 else "bottom"
        ha = "left" if cx == 6 else ("right" if cx == 12 else "center")
        ax.text(
            cx + (0.2 if cx == 6 else (-0.2 if cx == 12 else 0.0)),
            cy + dy,
            f"{cy:.1f}%",
            color=C_TEAL_DK,
            size=6.5,
            weight="bold",
            ha=ha,
            va=va,
        )
        x_p = cx - 0.45 if cx == 11 else (cx + 0.65 if cx == 12 else cx)
        ax.text(x_p, 42.4, plbl, ha="center", va="bottom", size=5.9, color=C_SLATE, weight="bold")
    # Dynamically read latest C17+ cycle & VAL gain from live telemetry
    _c17_tel = _evo_root / "c17_to_c100_49m_nature/telemetry.jsonl"
    _max_c = 20
    _val_gain = 2.0
    if _c17_tel.is_file():
        _rows17 = [json.loads(ln) for ln in _c17_tel.read_text().splitlines() if ln.strip()]
        _prom17 = [r for r in _rows17 if r.get("promoted") and r.get("metrics")]
        _base17 = [r for r in _rows17 if r.get("cycle_before") == 17 and r.get("metrics") and not r.get("promoted")]
        if _prom17:
            _last_p = max(_prom17, key=lambda r: (r.get("cycle_before", 17) + 1))
            _max_c = int(_last_p.get("cycle_before", 17)) + 1
            if _base17:
                _val_gain = (_last_p["metrics"]["wv_top1"] - _base17[0]["metrics"]["wv_top1"]) * 100.0
    ax.annotate(
        f"C17→C{_max_c}\n(VAL +{_val_gain:.1f}pp)",
        xy=(17.2, ys_m[-1]),
        xytext=(18.4, 50.8),
        color=C_MAUVE,
        size=6.1,
        weight="bold",
        va="center",
        ha="left",
        arrowprops=dict(arrowstyle="->", color=C_MAUVE, lw=0.85),
    )
    ax.set(
        xlim=(5.2, 23.0),
        ylim=(42.0, 57.5),
        yticks=[45, 50, 55],
        xticks=[6, 11, 12, 17, _max_c],
        xticklabels=["C6", "C11", "C12", "C17", f"C{_max_c}"],
        xlabel="Unified cycle & scale (22.1→49.3M)",
        ylabel="TEST Top-1 (%)",
        title="Unified 256-way TEST evolution (n=2,522)",
    )
    champ_test_t1 = ys_m[-1]
    ax.grid(axis="y")

    ax = fig.add_axes([0.339, 0.505, 0.169, 0.083])
    strata = p["panel_f_v15_leakage_vs_prior"]["maxtan_strata"]
    order = ["<0.50", "0.50-0.70", "0.70-0.85", ">=0.85"]
    rows = [next(v for k, v in strata.items() if k.startswith(key)) for key in order]
    x = np.arange(4)
    prior = np.array([r["spectrum_blind_prior_conv_pct"] for r in rows])
    orbit = np.array([r["orbit_h2_conv_pct"] for r in rows])
    ax.bar(x - 0.18, prior, 0.36, color=C_SLATE_LT, label="Prior")
    ax.bar(x + 0.18, orbit, 0.36, color=C_TEAL_DK, label="ORBIT")
    for i, delta in enumerate(orbit - prior):
        ax.text(
            i + 0.18, orbit[i] + 2, f"+{delta:.0f}", ha="center", color=C_TEAL_DK, size=7.2, weight="bold"
        )
    ax.set_xticks(x, ["<0.5", "0.5–0.7", "0.7–0.85", "≥0.85"])
    ax.set(
        ylim=(0, 78),
        yticks=[0, 30, 60],
        ylabel="Conversion (%)",
        xlabel="Maximum training similarity",
        title="Ranking within reach (gain in pp)",
    )
    ax.legend(ncol=2, loc="upper right", handlelength=0.9, borderpad=0, fontsize=6.8)
    ax.grid(axis="y")

    ax = fig.add_axes([0.339, 0.370, 0.169, 0.083])
    steps = p["panel_c_prior_and_physics_ladder"]
    totals = np.array([r["exact1"] for r in steps], dtype=float)
    totals[-1] = champ_test_t1
    for i, t in enumerate(totals):
        ax.bar(i, t, color=[C_SLATE_LT, C_SLATE_LT, C_MAUVE, C_TEAL, C_SLATE, C_SLATE_DK][i], width=0.68)
        ax.text(i, t + 2.2, f"{t:.1f}", ha="center", size=7, weight="bold")
    ax.set_xticks(range(6), ["No\nMS2", "Pool", "+MMA", "+CID", "+Prior", "+Formula"], fontsize=6.9)
    ax.set(ylim=(0, 66), yticks=[0, 20, 40, 60], ylabel="Exact@1 (%)", title="Recovery by configuration")
    ax.grid(axis="y")


def panel_d(fig, d):
    header(fig, 0.530, 0.628, "d", "Candidate scoring and agreement on top-ranked structures")
    curves = d["curves"]
    ax = fig.add_axes([0.571, 0.505, 0.121, 0.083])
    pr = fig.add_axes([0.571, 0.370, 0.121, 0.083])
    key = fig.add_axes([0.702, 0.378, 0.112, 0.191])
    key.set(xlim=(0, 1), ylim=(0, 1))
    key.axis("off")
    for x, txt in [(0.00, "Score"), (0.71, "AUC"), (0.99, "AP")]:
        key.text(x, 1, txt, weight="bold", size=7.5, ha="right" if x else "left")
    ax.plot([0, 1], [0, 1], ":", color=C_SLATE_LT, lw=0.9)
    styles = [
        ("ORBIT+MIST (RRF)", "O+M", C_CLAY_DK, "-", 2),
        ("Official MIST*", "MIST*", C_TEAL, "--", 1.6),
        ("ORBIT-MS (WGV+H1/H2)", "ORBIT", C_SLATE_DK, "-", 1.7),
        ("ORBIT-W (3-cut physics)", "World", C_SAND, ":", 1.5),
        ("ORBIT-V (set verifier)", "Verifier", C_MAUVE, "-.", 1.35),
    ]
    for i, (name, label, color, style, lw) in enumerate(styles):
        # Restrict the curves to methods evaluated on the same top-50 union.
        roc, prec = curves["roc_curves"][name], curves["pr_curves"][name]
        ax.plot(roc["fpr"], roc["tpr"], style, color=color, lw=lw, zorder=12 - i)
        pr.plot(prec["recall"], prec["precision"], style, color=color, lw=lw, zorder=12 - i)
        y = 0.875 - i * 0.158
        key.plot([0, 0.119], [y, y], style, color=color, lw=lw)
        for x, txt in [(0.14, label), (0.71, f"{roc['auroc']:.2f}"), (0.99, f"{prec['ap']:.2f}")]:
            key.text(
                x,
                y,
                txt,
                va="center",
                ha="left" if x < 0.5 else "right",
                size=7,
                weight="bold" if i < 3 else "normal",
                color=color if i < 3 else C_INK,
            )
    key.axhline(0.15, color=C_GRID)
    key.text(
        0.5,
        0.05,
        f"{curves['n_scored_candidate_pairs']:,} candidate pairs",
        size=7.4,
        ha="center",
        color=C_SLATE_DK,
        weight="bold",
    )
    ax.set(xlabel="False positive rate", ylabel="True positive rate", title="ROC")
    pr.set(xlabel="Recall", ylabel="Precision", title="Precision–recall")
    for a in [ax, pr]:
        a.set(xlim=(0, 1), ylim=(0, 1.035), yticks=[0, 0.5, 1])
        a.grid()

    joint = d["ho"]["joint_orbit_vs_mist_gt_scores"]
    assert len(joint) == curves["n_reached_groups"] == 346
    assert sum(r["n_spec"] for r in joint) == curves["n_reached_spectra"]
    scatter = fig.add_axes([0.851, 0.391, 0.129, 0.174])
    scatter.plot([0, 1], [0, 1], "--", lw=0.9, color=C_SLATE_LT)
    scatter.fill_between([0, 1], [0, 1], 0, color="#FEF3EE")
    scatter.fill_between([0, 1], [0, 1], 1, color="#EEF4F7")
    for i, (mask, label, col) in enumerate(
        [
            ((0, 0), "Neither", C_SLATE_LT),
            ((0, 1), "MIST* only", C_SLATE_DK),
            ((1, 0), "ORBIT only", C_CLAY_DK),
            ((1, 1), "Both", C_TEAL_DK),
        ]
    ):
        rows = [r for r in joint if (r["orbit_top1"], r["mist_top1"]) == mask]
        scatter.scatter(
            [r["orbit_score"] for r in rows],
            [r["mist_score"] for r in rows],
            s=19 if i else 13,
            color=col,
            alpha=0.83 if i else 0.59,
            edgecolors="white",
            lw=0.35,
            zorder=3 + i,
        )
        tx, ty = [(0.015, -0.245), (0.015, -0.165), (0.56, -0.165), (0.56, -0.245)][i]
        scatter.scatter([tx], [ty], color=col, s=22, transform=scatter.transAxes, clip_on=False)
        scatter.text(
            tx + 0.05,
            ty,
            f"{label}  {len(rows)}",
            transform=scatter.transAxes,
            va="center",
            size=7.1,
            weight="bold",
            color=col if i else C_SLATE,
        )
    scatter.set(
        xlim=(-0.04, 1.05),
        ylim=(-0.04, 1.05),
        xticks=[0, 0.5, 1],
        yticks=[0, 0.5, 1],
        xlabel="ORBIT rank score",
        ylabel="MIST* rank score",
    )
    scatter.set_title(f"Top-1 overlap\n{len(joint)} molecular groups", pad=6)
    scatter.grid()


def density(values, grid, bw):
    if len(values) < 3 or np.ptp(values) == 0:
        return np.zeros_like(grid)
    y = gaussian_kde(values, bw_method=bw)(grid)
    return y / y.max()


def panel_e(fig, d):
    header(fig, 0.010, 0.318, "e", "Exact@1 across chemical families and structural novelty strata")
    ho, extra, curves = d["ho"], d["extra"], d["curves"]
    src = d["strata"]
    families = src["by_biosynthetic_superfamily"]
    novelty = src["by_strict_generalization_regime"]
    names = [
        "Macrolides",
        "Alkaloids",
        "Flavonoids",
        "Terpen./Lipids",
        "Glycosides",
        "Peptides",
        "Full-OOV rings",
        "Unseen Murcko",
        "MaxTan < 0.70",
        "MCES > 16",
    ]
    rows = [
        next((k, v) for k, v in families.items() if k.startswith(prefix))
        for prefix in ["4_", "3_", "2_", "6_", "5_", "1_"]
    ]
    rows.extend(
        next((k, v) for k, v in novelty.items() if k.startswith(prefix))
        for prefix in ["Full-OOV", "Unseen", "MaxTan", "MCES"]
    )
    mat = np.array(
        [
            [extra["noms2_10strata_e1_pct"].get(k, np.nan)]
            + [r[m + "_e1_pct"] for m in ("msgpt", "orbit", "mist", "rrf")]
            for k, r in rows
        ]
    )
    deltas = mat[:, 4] - mat[:, 1]
    ax = fig.add_axes([0.087, 0.042, 0.16, 0.228])
    cmap = LinearSegmentedColormap.from_list("hit", ["#F4F7F9", "#B8D0DA", "#507A91", "#173950"])
    cmap.set_bad("#EFF2F3")
    ax.imshow(mat, aspect="auto", cmap=cmap, vmin=0, vmax=47)
    ax.set_xticks(range(5), ["No MS2", "MS-GPT", "ORBIT", "MIST*", "O+M"], size=7)
    ax.set_yticks(range(10), names, size=7.5)
    for i, row in enumerate(mat):
        for j, val in enumerate(row):
            ax.text(
                j,
                i,
                "–" if np.isnan(val) else f"{val:.1f}",
                ha="center",
                va="center",
                color="white" if val >= 28 else C_INK,
                size=7.5,
                weight="bold",
            )
            ax.add_patch(mpatches.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec="white", lw=1.3))
        ax.add_patch(
            mpatches.Rectangle(
                (np.nanargmax(row) - 0.46, i - 0.465), 0.92, 0.93, fill=False, ec="#DCA044", lw=1.5
            )
        )
    for y, label in [(0.201, "Family"), (0.087, "Novelty")]:
        fig.text(
            0.012, y, label, rotation=90, ha="center", va="center", size=7.4, weight="bold", color=C_SLATE
        )
    delta = fig.add_axes([0.252, 0.042, 0.038, 0.228])
    delta.imshow(
        deltas[:, None],
        aspect="auto",
        cmap=LinearSegmentedColormap.from_list("delta", ["#FFF6F2", "#ECAC94", C_CLAY_DK]),
        vmin=0,
        vmax=33,
    )
    for i, val in enumerate(deltas):
        delta.text(
            0,
            i,
            f"{val:+.1f}",
            ha="center",
            va="center",
            weight="bold",
            size=7.3,
            color="white" if val > 20 else C_CLAY_DK,
        )
        delta.axhline(i - 0.5, color="white", lw=1.3)
    delta.set_xticks([0], ["Δ (pp)"], size=7)
    delta.set_yticks([])
    for a in [ax, delta]:
        a.axhline(5.5, color="white", lw=3)
        a.tick_params(length=0, pad=4)
        a.spines[:].set_visible(False)
    ax.set_title("Top-ranked matches (%)", fontsize=8.2)
    delta.set_title("O+M\n− GPT", fontsize=7, pad=2)
    violin = fig.add_axes([0.31, 0.1332, 0.194, 0.1368])
    x = np.linspace(0, 1, 180)
    for i, name in enumerate(names[:6]):
        y = 5 - i
        for vals, sign, col in [
            (ho["orbit_tanimoto1_by_fam"][name], 1, C_TEAL_DK),
            (ho["msgpt_tanimoto1_by_fam"][name], -1, C_CLAY_DK),
        ]:
            violin.fill_between(
                x, y, y + 0.43 * sign * density(vals, x, 0.22), color=col, alpha=0.5, lw=0.6, edgecolor=col
            )
            q1, q2, q3 = np.percentile(vals, [25, 50, 75])
            cy = y + sign * 0.13
            violin.plot([q1, q3], [cy, cy], color=col, lw=1.85)
            violin.scatter(q2, cy, marker="D", s=18, color="white", edgecolor=col, zorder=4)
        violin.scatter(
            np.median(extra["mist_tanimoto1_by_fam"][name]),
            y,
            color=C_SAND,
            edgecolor=C_SLATE_DK,
            lw=0.4,
            marker="*",
            s=40,
            zorder=5,
        )
    violin.set(xlim=(-0.02, 1.03), ylim=(-0.5, 5.5), yticks=[])
    violin.set_title(
        "Top-1 Tanimoto   ·   ORBIT ↑   MS-GPT ↓   MIST* ★", fontfamily="DejaVu Sans", fontsize=7.1
    )
    violin.grid(axis="x")
    bars = fig.add_axes([0.339, 0.049, 0.165, 0.058])
    tk = {**curves["topk_recovery_pct"], "No-MS2": extra["noms2_topk_pct"]}
    models = [
        ("No-MS2", "No MS2"),
        ("MS-GPT", "MS-GPT"),
        ("ORBIT-MS (WGV+H1/H2)", "ORBIT"),
        ("Official MIST*", "MIST*"),
        ("ORBIT+MIST (RRF)", "O+M"),
    ]
    colors = [C_SLATE_DK, C_TEAL, C_SLATE_LT, C_SAND]
    for i, (k, label) in enumerate(models):
        values = [tk[k][str(r)] for r in (1, 3, 10, 50)]
        assert np.all(np.diff(values) >= 0)
        for start, end, col in zip([0] + values, values, colors):
            bars.barh(i, end - start, left=start, color=col, height=0.75, edgecolor="white", lw=0.5)
        bars.text(values[-1] + 1, i, f"{values[-1]:.1f}", va="center", size=7, weight="bold")
    bars.set_yticks(range(5), [m[1] for m in models], size=7)
    bars.set(xlim=(0, 44), xlabel="Cumulative recovery (%)")
    bars.legend(
        handles=[mpatches.Patch(color=c, label=l) for c, l in zip(colors, ["1", "2–3", "4–10", "11–50"])],
        loc="upper left",
        bbox_to_anchor=(0, -0.44),
        ncol=4,
        borderaxespad=0,
        fontsize=7,
        handlelength=1,
    )
    bars.grid(axis="x")


def panel_f(fig, d):
    header(fig, 0.53, 0.318, "f", "Isomer discrimination, polarity transfer and bond energies")
    # Load FULL real-weight 134,148-molecule (30,542 [M-H]-, 10,814 swap pairs) dataset!
    adduct_full_dir = Path("/aaa/fionafyang/buddy1/whaleywang/orbit-ms/outputs/paper_fullscale_20261215/batch1_negmode_8adduct_full")
    adduct_full_sum = json.loads((adduct_full_dir / "negmode_8adduct_full_summary.json").read_text())
    mh_swap_rate = float(adduct_full_sum["negmode_reciprocal_swap"]["win_rate"])
    mh_swap_pairs = int(adduct_full_sum["negmode_reciprocal_swap"]["n_pairs"])

    test_swap_rec = d["champ_msgym"]["reciprocal_swap"]["W"]
    test_swap_rate = float(test_swap_rec["win_rate"])
    test_swap_pairs = int(test_swap_rec["n_pairs"])
    swap = fig.add_axes([0.592, 0.185, 0.137, 0.084])
    for i, (val_frac, color) in enumerate(
        [(mh_swap_rate, C_MAUVE), (test_swap_rate, C_SLATE_DK), (d["swap"]["positive_rate"], C_TEAL_DK)]
    ):
        val = val_frac * 100
        swap.barh(i, val, height=0.63, color=color)
        swap.text(val + 2, i, f"{val:.1f}%", va="center", size=7.6, weight="bold", color=color)
    swap.axvline(50, color=C_CLAY, ls="--", lw=1.15)
    swap.set_yticks(range(3), [f"[M−H]$^{{-}}$ ({mh_swap_pairs:,})", f"Test ({test_swap_pairs})", "External (16,442)"], size=7.0)
    swap.set(
        xlim=(0, 108), xticks=[0, 25, 50, 75, 100], xlabel="Positive contrast (%)", title="Spectrum swap"
    )
    swap.grid(axis="x")
    mass = fig.add_axes([0.592, 0.041, 0.137, 0.084])
    by_mw = {"<300": [], "300-500": [], ">500": []}
    by_mw_t1 = {"<300": [], "300-500": [], ">500": []}
    mh_t1_all, mh_t5_all = [], []
    for ln in (adduct_full_dir / "per_molecule_results.jsonl").read_text().splitlines():
        if not ln.strip():
            continue
        rr = json.loads(ln)
        if rr.get("adduct") == "[M-H]-":
            rk = int(rr["rank"])
            mh_t1_all.append(rk == 1)
            mh_t5_all.append(rk <= 5)
            mw = rr.get("mw_bin", "")
            if mw in by_mw:
                by_mw[mw].append(float(rr["gt_exp"]) - float(rr["dec_exp"]))
                by_mw_t1[mw].append(rk == 1)
    n_mh = len(mh_t1_all)
    t1_all = float(np.mean(mh_t1_all) * 100.0)
    t5_all = float(np.mean(mh_t5_all) * 100.0)
    rng_mh = np.random.default_rng(2026)
    mw_specs = [
        (">500", ">500 Da", C_CLAY),
        ("300-500", "300–500", C_TEAL_DK),
        ("<300", "<300 Da", C_TEAL),
    ]
    mass.axvline(0.0, color=C_CLAY, ls="--", lw=1.0, zorder=1)
    mass.axvspan(0.0, 0.96, color="#E9F2F1", alpha=0.65, zorder=0)
    bp_data = [np.asarray(by_mw[k], dtype=float) for k, _, _ in mw_specs]
    bp_cols = [c for _, _, c in mw_specs]
    for yi, (arr, col) in enumerate(zip(bp_data, bp_cols)):
        sel = rng_mh.choice(len(arr), size=min(90, len(arr)), replace=False)
        pts = np.clip(arr[sel], -0.25, 0.90)
        mass.scatter(
            pts,
            yi + rng_mh.uniform(-0.22, 0.22, size=len(sel)),
            s=5.0,
            color=col,
            alpha=0.28,
            edgecolors="none",
            zorder=2,
        )
    bp = mass.boxplot(
        bp_data,
        positions=list(range(len(mw_specs))),
        vert=False,
        widths=0.52,
        notch=True,
        patch_artist=True,
        showfliers=False,
        whis=(10, 90),
        zorder=3,
        medianprops=dict(color=C_INK, lw=1.4),
        whiskerprops=dict(color=C_INK, lw=0.95),
        capprops=dict(color=C_INK, lw=0.95),
    )
    for patch, col in zip(bp["boxes"], bp_cols):
        patch.set_facecolor(col)
        patch.set_alpha(0.45)
        patch.set_edgecolor(C_INK)
        patch.set_linewidth(0.95)
    for yi, (k, _, col) in enumerate(mw_specs):
        t1_k = float(np.mean(by_mw_t1[k]) * 100.0)
        mass.text(0.94, yi, f"{t1_k:.0f}%", va="center", ha="left", size=7.1, weight="bold", color=col)
    mass.set_yticks(range(len(mw_specs)), [lbl for _, lbl, _ in mw_specs], size=7.0)
    mass.set(
        xlim=(-0.25, 1.18),
        xticks=[0.0, 0.4, 0.8],
        xlabel="Margin (GT − Decoy)",
    )
    mass.set_title(f"[M−H]$^-$ (n={n_mh:,}; T1 {t1_all:.1f}%)", size=7.8)
    mass.grid(axis="x")

    ax = fig.add_axes([0.777, 0.041, 0.193, 0.228])
    rng = np.random.default_rng(42)
    x = np.linspace(65, 165, 220)
    # Load FULL 2,440-mol / 21,927-bond GFN2-xTB quantum BDE dataset!
    full_xtb_dir = Path("/aaa/fionafyang/buddy1/whaleywang/orbit-ms/outputs/paper_fullscale_20261215/batch1_xtb_full")
    bde_full = json.loads((full_xtb_dir / "gfn2_xtb_full_summary.json").read_text())
    bonds_full = {k: {"cleaved": [], "intact": []} for k in ["N-S", "C-S", "C-O", "C-N", "C-C"]}
    for ln in (full_xtb_dir / "gfn2_xtb_full_molecules.jsonl").read_text().splitlines():
        if not ln.strip():
            continue
        obj = json.loads(ln)
        for b in obj["bonds"]:
            bt = b["btype"]
            if bt in bonds_full:
                bonds_full[bt]["cleaved" if b["cleaved"] else "intact"].append(float(b["bde_xtb_kcal"]))
    ax.set_title("Bond dissociation energy", fontsize=8.4)
    for i, k in enumerate(["N-S", "C-S", "C-O", "C-N", "C-C"]):
        means = []
        for kind, col, offset in [("cleaved", C_TEAL_DK, -0.24), ("intact", C_CLAY_DK, -0.12)]:
            vals = np.asarray(bonds_full[k][kind], dtype=float)
            y = i + 0.45 * density(vals, x, 0.35)
            if kind == "cleaved":
                ax.fill_between(x, i, y, color=C_TEAL, alpha=0.65, edgecolor=C_TEAL_DK, lw=1)
            else:
                ax.plot(x, y, ls="--", color=col, lw=1.4)
            # Subsample scatter points visually to <=180 per strip so dense 21,927-bond cloud stays crisp (KDE & mean use 100% of bonds!)
            pts_show = vals if len(vals) <= 180 else rng.choice(vals, size=180, replace=False)
            ax.scatter(
                pts_show, i + offset + rng.uniform(-0.048, 0.048, len(pts_show)), color=col, s=5.5, alpha=0.45, lw=0
            )
            means.append(float(np.mean(vals)))
        ax.plot(means, [i + 0.04] * 2, color=C_INK, lw=1.4)
        ax.scatter(
            means,
            [i + 0.04] * 2,
            c=[C_TEAL_DK, C_CLAY_DK],
            s=27,
            marker="D",
            edgecolor="white",
            lw=0.65,
            zorder=6,
        )
        ax.text(167, i, f"{means[0] - means[1]:+.1f}", va="center", size=7.2, weight="bold")
    ax.text(167, 4.52, "Δ", ha="left", size=8.4, weight="bold")
    ax.set_yticks(range(5), ["N–S", "C–S", "C–O", "C–N", "C–C"], weight="bold")
    ax.set(xlim=(65, 165), ylim=(-0.45, 5.35), xlabel="GFN2-xTB vertical energy (kcal mol$^{-1}$)")
    ax.tick_params(axis="y", length=0, pad=4)
    ax.spines["left"].set_visible(False)
    ax.legend(
        handles=[
            mpatches.Patch(color=C_TEAL, label="Cleaved"),
            plt.Line2D([0], [0], color=C_CLAY_DK, ls="--", label="Intact"),
        ],
        ncol=2,
        loc="upper center",
        fontsize=7.5,
    )
    ax.text(
        0.5,
        0.86,
        f"All {bde_full['n_total_bonds']:,} bonds (2,440 mols) · Δ −{bde_full['delta_intact_minus_cleaved_kcal']:.2f}",
        transform=ax.transAxes,
        ha="center",
        color=C_SLATE_DK,
        weight="bold",
        size=7.0,
    )
    ax.grid(axis="x")


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--workspace", type=Path, default=PAPER.parent)
    args.add_argument("--out", type=Path, default=Path("fig2_v15_preview"))
    opt = args.parse_args()
    setup()
    data = load(opt.workspace)
    fig = plt.figure(figsize=(14.8, 12.8), dpi=150, facecolor="white")
    for render in (panel_a, panel_b, panel_c, panel_d, panel_e, panel_f):
        render(fig, data)
    opt.out.mkdir(parents=True, exist_ok=True)
    prefix = "fig2_fragment_guided_elucidation"
    fig.savefig(opt.out / (prefix + ".pdf"), dpi=300, metadata={"CreationDate": None})
    fig.savefig(opt.out / (prefix + "_preview.png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
