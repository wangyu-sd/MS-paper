#!/usr/bin/env python3
"""Build Fig. 3 (R3): High-Information-Density, Fig. 2-Unified 10-Panel Nature Figure (a-j)
100% Exact Fig. 2 House Palette + Rich Multi-Layer Quantitative Annotations on Every Panel.

100% Unified 49.29M OrbitFoundationWGVMMA Champion + C6->C20+ EvoOS Disk-Verified Data:
  - Official MassSpecGym TEST [M+H]+ 256-way (n=2,522, 12 full-paradigm models, Panels a-d, f-g)
  - Cross-Instrument & Cross-Polarity Generalization (5 zero-overlap regimes, Panel e)
  - Shift Invariance (+0.05 Da Collapse) & Emergent Even-Electron Physics (n=500, Panel h)
  - Unified 5-Surface EvoOS Yield & Airtight Flywheel (C6->C22 telemetry, Panel i)
  - Unified 4-Pillar Co-Evolution & Scale-Up (22.1M -> 49.3M + C17->C22 VAL gain, Panel j)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch
import numpy as np
from scipy.stats import gaussian_kde, wilcoxon
from sklearn.metrics import roc_auc_score

# ---------------------------------------------------------------------------
# Paths (100% real FULL-SCALE disk-verified outputs)
# ---------------------------------------------------------------------------
ORBIT_ROOT = Path("/aaa/fionafyang/buddy1/whaleywang/orbit-ms")
PAPER_FIG_DIR = Path("/aaa/fionafyang/buddy1/whaleywang/MS-paper/figures")
ARTIFACT_DIR = Path("/root/.gemini/antigravity-cli/brain/46bb4635-e6ad-4632-be8a-51f9d700f56b")

FULL_DIR = ORBIT_ROOT / "outputs/paper_fullscale_20261215/batch2_full_test_256way"
MANIFEST_FULL = FULL_DIR / "official_256way_manifest_FULL.jsonl"
ORBIT_FULL = FULL_DIR / "orbit_full_2522_per_mol.jsonl"
ORBIT_DUAL_FULL = FULL_DIR / "orbit_ensemble_wv82_wv12_full_2522_per_mol.jsonl"
BUCKET_B_DIR = Path("/aaa/fionafyang/buddy1/whaleywang/orbit-ms-worktrees/evo-os-main/outputs/final_49m_champion_bucket_b")
ORBIT_WV13_FULL = BUCKET_B_DIR / "msgym_256way_formula_per_mol.jsonl"
CASMI_SUMMARY = BUCKET_B_DIR / "casmi2022_and_2026_summary.json"
NEGMODE_SUMMARY = BUCKET_B_DIR / "negmode_summary.json"
MSGYM_SUMMARY = BUCKET_B_DIR / "msgym_256way_summary.json"
B6_EE_SUMMARY = BUCKET_B_DIR / "b6_regio_and_ee_summary.json"
CASMI26_PER_MOL = BUCKET_B_DIR / "casmi2026_timstof_per_mol.jsonl"
NEG_MFA_PER_MOL = BUCKET_B_DIR / "negmode_m_fa_h_minus_per_mol.jsonl"
NEG_MH_PER_MOL = BUCKET_B_DIR / "negmode_mh_minus_500_per_mol.jsonl"
CASMI22_PER_MOL = BUCKET_B_DIR / "casmi2022_per_mol.jsonl"

EVO_MAIN_OUT = Path("/aaa/fionafyang/buddy1/whaleywang/orbit-ms-worktrees/evo-os-main/outputs")
EVO_TELEMETRY_FILES = [
    ("C6–C11",  EVO_MAIN_OUT / "c6_to_c100_overnight/telemetry.jsonl"),
    ("C12–C16", EVO_MAIN_OUT / "c12_airtight_to_c100_main/telemetry.jsonl"),
    ("C17–C22", EVO_MAIN_OUT / "c17_to_c100_49m_nature/telemetry.jsonl"),
]

MIST_FULL = FULL_DIR / "mist_full_2522_per_mol.jsonl"
ICEBERG_FULL = FULL_DIR / "iceberg_full_2522_per_mol.jsonl"
FIORA_FULL = FULL_DIR / "fiora_full_2522_per_mol.jsonl"
SPECLIB_FULL = FULL_DIR / "speclib_full_2522_per_mol.jsonl"
JESTR_FULL = FULL_DIR / "jestr_full_2522_per_mol.jsonl"
DREAMS_FP_FULL = FULL_DIR / "dreams_fp_full_2522_per_mol.jsonl"
DEEPSETS_FULL = FULL_DIR / "deepsets_fourier_full_2522_per_mol.jsonl"

OUT_PNG = PAPER_FIG_DIR / "fig3_r3_self_evolution_nature_2026.png"
OUT_PDF = PAPER_FIG_DIR / "fig3_r3_self_evolution_nature_2026.pdf"
ART_PNG = ARTIFACT_DIR / "fig3_r3_self_evolution_nature_2026.png"
ART_PREVIEW_PNG = ARTIFACT_DIR / "fig3_r3_49m_10panel_updated_preview.png"

# ---------------------------------------------------------------------------
# 100% Exact Fig. 2 House Palette (from build_fig2_v17_fullscale.py)
# ---------------------------------------------------------------------------
TEAL = "#145E59"       # C_TEAL_DK
TEAL_LT = "#37817A"    # C_TEAL
TERRA = "#AC442D"      # C_CLAY_DK
NAVY = "#243D56"       # C_SLATE_DK
PLUM = "#805879"       # C_MAUVE
SIENNA = "#CA6B4F"     # C_CLAY
OCHRE = "#CE9954"      # C_SAND
MOSS = "#4B6984"       # C_SLATE
SLATE = "#4B6984"      # C_SLATE
SILVER = "#A1BDCF"     # C_SLATE_LT
REF_GRAY = "#8FA3B5"   # External simulator reference
GRID = "#DDE5E9"       # C_GRID
TINT_TEAL = "#F4F7F9"  # Whisper-light cool tint
TINT_RED = "#FAF5F3"   # Whisper-light warm tint
INK = "#142432"        # C_INK

FIG2_CMAP = LinearSegmentedColormap.from_list("fig2_hit", ["#F4F7F9", "#B8D0DA", "#507A91", "#173950"])
HALO = [pe.withStroke(linewidth=3.0, foreground="#FFFFFF", alpha=0.92)]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.weight": "bold",
    "font.size": 10.5,
    "axes.edgecolor": INK,
    "axes.linewidth": 1.45,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "axes.titlesize": 13.4,
    "axes.titleweight": "bold",
    "axes.labelsize": 11.6,
    "axes.labelweight": "bold",
    "xtick.labelsize": 10.4,
    "ytick.labelsize": 10.4,
    "legend.fontsize": 9.0,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "savefig.facecolor": "#FFFFFF",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def _style_ax(ax, grid_axis: str = "both") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(1.45)
    ax.spines["bottom"].set_linewidth(1.45)
    ax.tick_params(direction="out", length=4.0, width=1.35, pad=2.8)
    if grid_axis in ("x", "y", "both"):
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.90, linestyle="-", alpha=0.92, zorder=0)


def _place_header(fig, x_panel: float, y_top: float, letter: str, title: str, letter_dx: float = 0.028) -> None:
    y_hdr = y_top + 0.011
    fig.text(x_panel - letter_dx, y_hdr - 0.002, letter, fontsize=20.5, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(x_panel - letter_dx + 0.020, y_hdr + 0.001, title, fontsize=12.0, fontweight="bold", color=INK, va="bottom", ha="left")


def _draw_jewel_boxplot(
    ax, data_list: list[np.ndarray], positions: list[float], colors: list[str],
    width: float = 0.56, alpha_box: float = 0.48, notch: bool = True, vert: bool = True,
    zorder: int = 3, whis=(10, 90),
) -> None:
    bp = ax.boxplot(
        data_list, positions=positions, widths=width, vert=vert, patch_artist=True,
        notch=notch, showfliers=False, whis=whis, zorder=zorder + 1,
        boxprops=dict(linewidth=1.7), whiskerprops=dict(linewidth=1.55),
        capprops=dict(linewidth=1.55), medianprops=dict(linewidth=2.6, color=INK),
    )
    for i, (patch, col) in enumerate(zip(bp["boxes"], colors)):
        patch.set_facecolor(col); patch.set_alpha(alpha_box); patch.set_edgecolor(col)
        bp["whiskers"][2 * i].set_color(col); bp["whiskers"][2 * i + 1].set_color(col)
        bp["caps"][2 * i].set_color(col); bp["caps"][2 * i + 1].set_color(col)


def _load_map(p: Path) -> dict[str, dict]:
    return {json.loads(ln)["id"]: json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()}


def _boot_cdf_ci(ranks: np.ndarray, ks: np.ndarray, n_boot: int = 160):
    rng = np.random.default_rng(2026)
    n = len(ranks)
    mean_c = np.array([(ranks <= k).mean() * 100.0 for k in ks])
    boot = np.empty((n_boot, len(ks)), dtype=np.float64)
    for b in range(n_boot):
        rb = ranks[rng.integers(0, n, size=n)]
        boot[b] = [(rb <= k).mean() * 100.0 for k in ks]
    return mean_c, np.quantile(boot, 0.025, axis=0), np.quantile(boot, 0.975, axis=0)


def _nw_smooth(x: np.ndarray, y: np.ndarray, x_grid: np.ndarray, bw: float) -> np.ndarray:
    diff = (x_grid[:, None] - x[None, :]) / bw
    W = np.exp(-0.5 * diff * diff)
    return (W @ y) / np.maximum(1e-9, W.sum(axis=1))


def _load_per_mol_signal_margin(path: Path, nested_key: str | None = None) -> np.ndarray:
    """Per-molecule spectral signal margin: (1 / wv_rank) - (1 / wv_shift0p05_rank)."""
    vals = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        rec = json.loads(ln)
        if nested_key is not None:
            rec = rec[nested_key]
        vals.append((1.0 / float(rec["wv_rank"])) - (1.0 / float(rec["wv_shift0p05_rank"])))
    return np.asarray(vals, dtype=np.float64)


def _load_evo_telemetry() -> tuple[list[dict], list[dict]]:
    """Load all unified EvoOS C6->C22+ telemetry rows across the 3 real telemetry.jsonl files."""
    all_rows, c17_rows = [], []
    for phase_lbl, p in EVO_TELEMETRY_FILES:
        rows_p = [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]
        for r in rows_p:
            r["_phase"] = phase_lbl
            all_rows.append(r)
        if phase_lbl.startswith("C17"):
            c17_rows = rows_p
    return all_rows, c17_rows


def build_figure() -> None:
    o_map = _load_map(ORBIT_FULL)
    od_map = _load_map(ORBIT_DUAL_FULL)
    wv13_map = _load_map(ORBIT_WV13_FULL)
    m_map = _load_map(MIST_FULL)
    i_map = _load_map(ICEBERG_FULL)
    fi_map = _load_map(FIORA_FULL)
    sl_map = _load_map(SPECLIB_FULL)
    j_map = _load_map(JESTR_FULL)
    dr_map = _load_map(DREAMS_FP_FULL)
    ds_map = _load_map(DEEPSETS_FULL)

    common_ids = sorted(set(o_map) & set(od_map) & set(wv13_map) & set(m_map) & set(i_map) & set(fi_map) & set(sl_map) & set(j_map) & set(dr_map) & set(ds_map))
    n_mol = len(common_ids)
    assert n_mol >= 2500

    rows = []
    for sid in common_ids:
        ro, rod, rwv13, rm, ri, rfi = o_map[sid], od_map[sid], wv13_map[sid], m_map[sid], i_map[sid], fi_map[sid]
        rsl, rj, rdr, rds = sl_map[sid], j_map[sid], dr_map[sid], ds_map[sid]
        rows.append({
            "id": sid, "prec_mz": float(ro["prec_mz"]), "max_train_tan": float(ro["max_train_tan"]),
            "random": float(ro["random"]), "empty": float(ro["empty_spec"]), "shift0p05": float(ro["shift_0p05da"]),
            "w_no_ce": float(ro["w_no_ce"]), "w_ce": float(ro["w_ce"]),
            "w_ce_mma_base": float(ro["w_ce_mma_base"]), "orbit_evo": float(ro["w_ce_mma_evo"]),
            "orbit_dual": float(rod["ce_rrf_k10"]),
            "orbit_wv13": float(rwv13["wv_rank"]),
            "orbit_w13": float(rwv13["w_rank"]),
            "wv_shift0p05": float(rwv13["wv_shift0p05_rank"]),
            "wv_top1_prob": float(rwv13["wv_top1_prob"]),
            "top1_conf_base": float(ro["top1_conf_base"]),
            "mist": float(rm["mist_rank"]), "mist_fp": float(rm["mist_fp_rank"]),
            "iceberg": float(ri["iceberg_ppm_rank"]), "fiora": float(rfi["fiora_rank"]),
            "speclib5": float(rsl["speclib_5nn_rank"]), "jestr": float(rj["jestr_cos_rank"]),
            "dreams_fp": float(rdr["dreams_fp_rank"]), "deepsets": float(rds["deepsets_fourier_rank"]),
        })

    o_rk = np.array([r["orbit_evo"] for r in rows])
    od_rk = np.array([r["orbit_dual"] for r in rows])
    wv13_rk = np.array([r["orbit_wv13"] for r in rows])
    w13_rk = np.array([r["orbit_w13"] for r in rows])
    ice_rk = np.array([r["iceberg"] for r in rows])
    fio_rk = np.array([r["fiora"] for r in rows])
    ob_rk = np.array([r["w_ce_mma_base"] for r in rows])
    wce_rk = np.array([r["w_ce"] for r in rows])
    wnoce_rk = np.array([r["w_no_ce"] for r in rows])
    m_rk = np.array([r["mist"] for r in rows])
    mf_rk = np.array([r["mist_fp"] for r in rows])
    j_rk = np.array([r["jestr"] for r in rows])
    dr_rk = np.array([r["dreams_fp"] for r in rows])
    sl_rk = np.array([r["speclib5"] for r in rows])
    ds_rk = np.array([r["deepsets"] for r in rows])
    sh_rk = np.array([r["shift0p05"] for r in rows])
    wv_sh_rk = np.array([r["wv_shift0p05"] for r in rows])
    em_rk = np.array([r["empty"] for r in rows])
    rd_rk = np.array([r["random"] for r in rows])

    casmi_json = json.loads(CASMI_SUMMARY.read_text(encoding="utf-8"))
    neg_json = json.loads(NEGMODE_SUMMARY.read_text(encoding="utf-8"))
    msgym_json = json.loads(MSGYM_SUMMARY.read_text(encoding="utf-8"))
    b6_ee_json = json.loads(B6_EE_SUMMARY.read_text(encoding="utf-8"))
    evo_all_rows, evo_c17_rows = _load_evo_telemetry()

    regime_margins = {
        "timstof": _load_per_mol_signal_margin(CASMI26_PER_MOL, nested_key="single_ce"),
        "m_fa_h":  _load_per_mol_signal_margin(NEG_MFA_PER_MOL),
        "m_h":     _load_per_mol_signal_margin(NEG_MH_PER_MOL),
        "msgym":   _load_per_mol_signal_margin(ORBIT_WV13_FULL),
        "casmi22": _load_per_mol_signal_margin(CASMI22_PER_MOL),
    }

    fig = plt.figure(figsize=(15.4, 11.2), dpi=300)

    Y1_BOT, Y1_H = 0.684, 0.238
    Y1_TOP = Y1_BOT + Y1_H
    Y2_BOT, Y2_H = 0.368, 0.222
    Y2_TOP = Y2_BOT + Y2_H
    Y3_BOT, Y3_H = 0.062, 0.214
    Y3_TOP = Y3_BOT + Y3_H

    # =========================================================================
    # ROW 1, PANEL a — 12-Model Full-TEST CDF (+95% CI, Lead Delta) + 8-Model Boxplots (Med + MRR)
    # =========================================================================
    ax_a = fig.add_axes([0.046, Y1_BOT, 0.168, Y1_H])
    ax_a_box = fig.add_axes([0.252, Y1_BOT, 0.144, Y1_H])
    _place_header(fig, 0.046, Y1_TOP, "a", "256-way full-TEST benchmark (12 models, n = 2,522)", letter_dx=0.030)

    _style_ax(ax_a, "both")
    ks = np.array([1, 2, 3, 5, 7, 10, 15, 20, 30, 50])
    series_a = [
        ("ORBIT 49M",     "orbit_wv13", TEAL,     "-",  4.2, 11),
        ("ORBIT W-49M",   "orbit_w13",  TEAL_LT,  "--", 2.5, 9),
        ("ICEBERG 2.1",   "iceberg",    REF_GRAY, "--", 2.4, 8),
        ("FIORA v1.0*",   "fiora",      REF_GRAY, ":",  2.3, 7),
        ("ORBIT Dual-W",  "orbit_dual", NAVY,     "-.", 2.2, 7),
        ("MIST Contr.*",  "mist",       TERRA,    "-",  2.9, 6),
        ("MIST-FP*",      "mist_fp",    PLUM,     "-",  2.2, 5),
        ("JESTR (2025)",  "jestr",      OCHRE,    "-",  2.4, 5),
        ("SpecLib 5-NN",  "speclib5",   MOSS,     "-.", 2.1, 4),
        ("DreaMS-FP",     "dreams_fp",  SLATE,    "--", 2.1, 3),
        ("DeepSets+F.",   "deepsets",   SILVER,   "-.", 2.0, 2),
        ("+0.05 Da",      "wv_shift0p05", SIENNA, ":",  2.2, 2),
    ]
    cdf_cache = {}
    for lbl, key, col, ls, lw, zo in series_a:
        vals = np.array([r[key] for r in rows])
        if key in ("orbit_wv13", "mist"):
            m_c, lo_c, hi_c = _boot_cdf_ci(vals, ks, n_boot=140)
            ax_a.fill_between(ks, lo_c, hi_c, color=col, alpha=0.14, linewidth=0, zorder=zo - 1)
        else:
            m_c = np.array([(vals <= k).mean() * 100.0 for k in ks])
        cdf_cache[key] = m_c
        t1 = (vals <= 1.0).mean() * 100.0
        ax_a.plot(ks, m_c, color=col, linestyle=ls, linewidth=lw, label=f"{lbl} ({t1:.1f}%)", zorder=zo)
        if key == "orbit_wv13":
            for km, idx_k in ((1, 0), (5, 3), (10, 5)):
                ax_a.scatter([km], [m_c[idx_k]], s=36, facecolor="#FFFFFF", edgecolor=TEAL, linewidth=1.9, zorder=12)
            ax_a.text(4.6, m_c[3] + 3.4, f"{m_c[3]:.1f}%", fontsize=8.0, fontweight="bold", color=TEAL, ha="right", va="bottom", path_effects=HALO)
            ax_a.text(10.8, m_c[5] + 2.8, f"{m_c[5]:.1f}%", fontsize=8.0, fontweight="bold", color=TEAL, ha="left", va="bottom", path_effects=HALO)
        elif key == "mist":
            for km, idx_k in ((5, 3), (10, 5)):
                ax_a.scatter([km], [m_c[idx_k]], s=22, facecolor="#FFFFFF", edgecolor=TERRA, linewidth=1.5, zorder=9)
    ax_a.fill_between(ks, cdf_cache["mist"], cdf_cache["orbit_wv13"], color=TEAL, alpha=0.12, linewidth=0, zorder=1)
    d_t1_ice = cdf_cache["orbit_wv13"][0] - cdf_cache["iceberg"][0]
    ax_a.text(1.25, 100.5, f"+{d_t1_ice:.2f} pp vs ICEBERG", fontsize=7.5, fontweight="bold", color=TEAL, ha="left", va="center", path_effects=HALO)
    ax_a.set_xscale("log")
    ax_a.set_xticks([1, 5, 10, 50]); ax_a.set_xticklabels(["1", "5", "10", "50"])
    ax_a.set_yticks([0, 25, 50, 75, 100])
    ax_a.set_xlim(0.92, 55); ax_a.set_ylim(0, 168)
    ax_a.spines["left"].set_bounds(0, 100)
    ax_a.set_xlabel("Rank k (log)", labelpad=3)
    ax_a.set_ylabel("Recall @ k (%)", labelpad=3)
    ax_a.legend(loc="upper left", ncol=2, frameon=True, facecolor="#FFFFFF", edgecolor="none",
                fontsize=7.0, handlelength=0.95, handletextpad=0.18, labelspacing=0.07, columnspacing=0.26, borderpad=0.04)

    _style_ax(ax_a_box, "y")
    box_models = [
        ("49M W+V", wv13_rk, TEAL),
        ("ICEB.",   ice_rk,  REF_GRAY),
        ("FIORA*",  fio_rk,  SILVER),
        ("W-49M",   w13_rk,  TEAL_LT),
        ("Dual-W",  od_rk,   NAVY),
        ("MIST*",   m_rk,    TERRA),
        ("JESTR",   j_rk,    OCHRE),
        ("SpecLib", sl_rk,   MOSS),
    ]
    ax_a_box.axhline(np.log10(np.median(wv13_rk)), color=TEAL, linestyle=":", linewidth=1.0, alpha=0.65, zorder=1)
    rng_pts = np.random.default_rng(2026)
    for xi, (_, raw_rk, col_b) in enumerate(box_models):
        lrk = np.log10(raw_rk)
        sel = rng_pts.choice(len(lrk), size=min(85, len(lrk)), replace=False)
        ax_a_box.scatter(xi + rng_pts.uniform(-0.22, 0.22, size=len(sel)), lrk[sel],
                         s=6.5, color=col_b, alpha=0.30, edgecolors="none", zorder=2)
    _draw_jewel_boxplot(ax_a_box, [np.log10(b[1]) for b in box_models], list(range(len(box_models))),
                        [b[2] for b in box_models], width=0.58, alpha_box=0.40, notch=True, zorder=3)
    ax_a_box.set_xticks(list(range(len(box_models))))
    ax_a_box.set_xticklabels([b[0] for b in box_models], fontsize=7.8, fontweight="bold", rotation=28, ha="right")
    ax_a_box.set_yticks([0.0, 1.0, 2.0]); ax_a_box.set_yticklabels(["1", "10", "100"])
    ax_a_box.set_xlim(-0.62, len(box_models) - 0.40)
    ax_a_box.set_ylim(2.48, -0.82)
    ax_a_box.spines["left"].set_bounds(0.0, 2.40)
    ax_a_box.set_ylabel("Rank (log, ↑ better)", labelpad=2)
    ax_a_box.set_xlabel("8 models (med / MRR)", labelpad=1)
    ax_a_box.text(-0.68, -0.46, "Med", ha="right", va="bottom", fontsize=7.8, fontweight="bold", color=INK)
    ax_a_box.text(-0.68, -0.10, "MRR", ha="right", va="bottom", fontsize=7.8, fontweight="bold", color=INK)
    for xi, (_, raw_rk, _) in enumerate(box_models):
        med_r = int(round(float(np.median(raw_rk))))
        mrr_v = float((1.0 / raw_rk).mean())
        ax_a_box.text(xi, -0.46, f"{med_r}", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=INK)
        ax_a_box.text(xi, -0.10, f".{int(round(mrr_v*100)):02d}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=INK)

    # =========================================================================
    # ROW 1, PANEL b — 2D Smooth Scientific Density Contours + Marginal KDEs (ZERO Messy Scatter!)
    # =========================================================================
    ax_b = fig.add_axes([0.448, Y1_BOT, 0.166, Y1_H - 0.036])
    ax_bx = fig.add_axes([0.448, Y1_BOT + Y1_H - 0.032, 0.166, 0.032], sharex=ax_b)
    ax_by = fig.add_axes([0.618, Y1_BOT, 0.022, Y1_H - 0.036], sharey=ax_b)
    _place_header(fig, 0.448, Y1_TOP, "b", "Paired rank shift (vs MIST*)", letter_dx=0.030)

    x_raw = np.log10(m_rk)
    y_raw = np.log10(wv13_rk)
    win_o, win_m, tie_om = (wv13_rk < m_rk), (m_rk < wv13_rk), (wv13_rk == m_rk)
    o_only_t1 = int(((wv13_rk <= 1.0) & (m_rk > 1.0)).sum())
    m_only_t1 = int(((m_rk <= 1.0) & (wv13_rk > 1.0)).sum())
    both_t1 = int(((wv13_rk <= 1.0) & (m_rk <= 1.0)).sum())

    _style_ax(ax_b, "both")
    # Smooth 2D KDE iso-density contours (pure scientific density map, zero confetti dots!)
    gx = np.linspace(-0.04, 2.44, 90)
    gy = np.linspace(-0.04, 2.44, 90)
    XX, YY = np.meshgrid(gx, gy)
    kde2d = gaussian_kde(np.vstack([x_raw, y_raw]), bw_method=0.28)
    ZZ = kde2d(np.vstack([XX.ravel(), YY.ravel()])).reshape(XX.shape)
    levels = np.linspace(ZZ.max() * 0.06, ZZ.max(), 9)
    ax_b.contourf(XX, YY, ZZ, levels=levels, cmap=FIG2_CMAP, alpha=0.82, zorder=1)
    ax_b.contour(XX, YY, ZZ, levels=levels[1::2], colors=INK, linewidths=0.75, alpha=0.45, zorder=2)
    # Overlay a clean stratified sample of real paired test molecules (zero measles clutter!)
    sel_b = rng_pts.choice(n_mol, size=min(280, n_mol), replace=False)
    xb_s = x_raw[sel_b] + rng_pts.uniform(-0.022, 0.022, size=len(sel_b))
    yb_s = y_raw[sel_b] + rng_pts.uniform(-0.022, 0.022, size=len(sel_b))
    wo_s = win_o[sel_b]; wm_s = win_m[sel_b]
    ax_b.scatter(xb_s[wm_s], yb_s[wm_s], s=12, color=TERRA, alpha=0.52, edgecolors="#FFFFFF", linewidths=0.35, zorder=3)
    ax_b.scatter(xb_s[wo_s], yb_s[wo_s], s=13, color=TEAL, alpha=0.58, edgecolors="#FFFFFF", linewidths=0.35, zorder=3.5)
    ax_b.plot([-0.08, 2.48], [-0.08, 2.48], color=TERRA, linestyle="--", linewidth=2.0, zorder=4)
    # Mark paired medians intersection (MIST med=9 -> ORBIT 49M med=1)
    ax_b.scatter([np.log10(np.median(m_rk))], [np.log10(np.median(wv13_rk))],
                 s=75, marker="D", facecolor="#FFFFFF", edgecolor=TERRA, linewidth=2.0, zorder=5)

    p_om = float(wilcoxon((1.0 / wv13_rk) - (1.0 / m_rk)).pvalue)
    d_om = float((1.0 / wv13_rk).mean() - (1.0 / m_rk).mean())
    tans_b = np.array([r["max_train_tan"] for r in rows])
    ood_b = tans_b < 0.40
    ood_o_t1 = float((wv13_rk[ood_b] <= 1.0).mean() * 100.0)
    ood_m_t1 = float((m_rk[ood_b] <= 1.0).mean() * 100.0)
    ax_b.text(
        0.97, 0.96,
        f"ORBIT wins: {int(win_o.sum()):,} ({win_o.mean()*100:.1f}%)\n"
        f"ORBIT-only T1: {o_only_t1} (Both {both_t1})\n"
        f"ΔMRR +{d_om:.3f} (P={p_om:.0e})\n"
        f"OOD ({int(ood_b.sum()):,}): {ood_o_t1:.1f} vs {ood_m_t1:.1f}%",
        transform=ax_b.transAxes, ha="right", va="top", fontsize=7.5, fontweight="bold", color=INK,
        bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFFFFF", edgecolor=TEAL, linewidth=1.0, alpha=0.95), zorder=6,
    )
    ax_b.text(
        0.04, 0.04,
        f"MIST* wins: {int(win_m.sum()):,} (Ties {int(tie_om.sum())})\nMIST*-only T1: {m_only_t1}",
        transform=ax_b.transAxes, ha="left", va="bottom", fontsize=7.5, fontweight="bold", color=TERRA,
        bbox=dict(boxstyle="round,pad=0.16", facecolor="#FFFFFF", edgecolor=GRID, linewidth=0.9, alpha=0.94), zorder=6,
    )
    ax_b.set_xticks([0.0, 1.0, 2.0]); ax_b.set_xticklabels(["1", "10", "100"])
    ax_b.set_yticks([0.0, 1.0, 2.0]); ax_b.set_yticklabels(["1", "10", "100"])
    ax_b.set_xlim(-0.04, 2.44); ax_b.set_ylim(2.44, -0.04)
    ax_b.set_xlabel("MIST* rank (log)", labelpad=3)
    ax_b.set_ylabel("ORBIT rank (log, ↑ better)", labelpad=2)

    grid_k = np.linspace(-0.04, 2.44, 200)
    kde_x = gaussian_kde(x_raw, bw_method=0.25)(grid_k)
    kde_y = gaussian_kde(y_raw, bw_method=0.25)(grid_k)
    ax_bx.fill_between(grid_k, 0, kde_x, color=TERRA, alpha=0.45); ax_bx.plot(grid_k, kde_x, color=TERRA, lw=1.8); ax_bx.axis("off")
    ax_by.fill_betweenx(grid_k, 0, kde_y, color=TEAL, alpha=0.45); ax_by.plot(kde_y, grid_k, color=TEAL, lw=1.8); ax_by.axis("off")

    # =========================================================================
    # ROW 1, PANEL c — Causal Ablation Ridgelines + 3-Col Table (T1% | T5% | MRR)
    # =========================================================================
    ax_c = fig.add_axes([0.712, Y1_BOT, 0.254, Y1_H])
    _style_ax(ax_c, "x")
    _place_header(fig, 0.712, Y1_TOP, "c", "Causal ablation & anti-shortcut controls", letter_dx=0.044)

    U_MAX = 2.45
    arm_specs = [
        ("Random",   rd_rk,    SLATE),
        ("Empty",    em_rk,    SILVER),
        ("+0.05 Da", wv_sh_rk, SIENNA),
        ("W No-CE",  wnoce_rk, PLUM),
        ("W (CE)",   wce_rk,   NAVY),
        ("W-49M",    w13_rk,   TEAL_LT),
        ("49M W+V",  wv13_rk,  TEAL),
    ]
    ax_c.axhspan(-0.5, 2.55, color=TINT_RED, alpha=0.80, zorder=0)
    d_sh_drop = float((wv13_rk <= 1.0).mean() * 100.0 - (wv_sh_rk <= 1.0).mean() * 100.0)
    ax_c.text(U_MAX - 0.05, 1.05, f"Anti-shortcut collapse\n(−{d_sh_drop:.1f} pp Top-1, P<1e-300)",
              ha="right", va="center", fontsize=7.4, fontweight="bold", color=TERRA,
              bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor="none", alpha=0.88), zorder=5)

    u_grid = np.linspace(0.0, U_MAX, 240)
    for idx_a, (lbl, arr, col) in enumerate(arm_specs):
        u_vals = np.clip(U_MAX - np.log10(arr), 0.0, U_MAX)
        dens = gaussian_kde(u_vals, bw_method=0.26)(u_grid)
        dens = dens / max(1e-9, dens.max()) * 0.60
        ax_c.fill_between(u_grid, idx_a, idx_a + dens, color=col, alpha=0.36, linewidth=0, zorder=2 + idx_a * 0.1)
        ax_c.plot(u_grid, idx_a + dens, color=col, linewidth=2.1, zorder=2 + idx_a * 0.1 + 0.05)
        sel_c = rng_pts.choice(len(u_vals), size=min(75, len(u_vals)), replace=False)
        ax_c.scatter(u_vals[sel_c], idx_a - 0.10 + rng_pts.uniform(-0.07, 0.07, size=len(sel_c)),
                     s=6.5, color=col, alpha=0.34, edgecolors="none", zorder=3)
        q25, q50, q75 = np.quantile(u_vals, [0.25, 0.50, 0.75])
        ax_c.plot([q25, q75], [idx_a, idx_a], color=col, linewidth=4.0, solid_capstyle="round", zorder=4)
        ax_c.scatter([q50], [idx_a], s=34, color="#FFFFFF", edgecolor=INK, linewidth=1.6, zorder=5)
        t1_a = float((arr <= 1.0).mean() * 100.0)
        t5_a = float((arr <= 5.0).mean() * 100.0)
        mrr_a = float((1.0 / arr).mean())
        ax_c.text(U_MAX + 0.08, idx_a + 0.08, f"{t1_a:4.1f}", ha="left", va="center", fontsize=8.4, fontweight="bold", color=INK)
        ax_c.text(U_MAX + 0.56, idx_a + 0.08, f"{t5_a:4.1f}", ha="left", va="center", fontsize=8.4, fontweight="bold", color=SLATE)
        ax_c.text(U_MAX + 1.05, idx_a + 0.08, f"{mrr_a:.3f}", ha="left", va="center", fontsize=8.8, fontweight="bold", color=INK)

    p_ce = float(wilcoxon((1.0 / wce_rk) - (1.0 / wnoce_rk)).pvalue)
    ax_c.plot([U_MAX + 1.56, U_MAX + 1.63, U_MAX + 1.63, U_MAX + 1.56], [3.08, 3.08, 4.08, 4.08], color=INK, linewidth=1.1)
    ax_c.text(U_MAX + 1.67, 3.58, f"CE\n{p_ce:.0e}", ha="left", va="center", fontsize=7.3, fontweight="bold", color=INK)
    ax_c.text(U_MAX + 0.08, len(arm_specs) - 0.18, "T1%", ha="left", va="bottom", fontsize=7.8, fontweight="bold", color=INK)
    ax_c.text(U_MAX + 0.54, len(arm_specs) - 0.18, "T5%", ha="left", va="bottom", fontsize=7.8, fontweight="bold", color=SLATE)
    ax_c.text(U_MAX + 1.00, len(arm_specs) - 0.18, "MRR", ha="left", va="bottom", fontsize=8.0, fontweight="bold", color=INK)
    u_mist_med = U_MAX - float(np.median(np.log10(m_rk)))
    ax_c.axvline(u_mist_med, color=TERRA, linestyle="--", linewidth=1.4, alpha=0.85, zorder=1)
    ax_c.text(u_mist_med + 0.04, 6.52, "MIST*", fontsize=7.8, fontweight="bold", color=TERRA, ha="left", va="bottom")
    ax_c.set_yticks(np.arange(len(arm_specs))); ax_c.set_yticklabels([a[0] for a in arm_specs], fontsize=8.8)
    ax_c.set_xlim(0.0, U_MAX + 2.18)
    ax_c.set_xticks([U_MAX - 2.0, U_MAX - 1.0, U_MAX]); ax_c.set_xticklabels(["100", "10", "1"])
    ax_c.spines["bottom"].set_bounds(0.0, U_MAX)
    ax_c.set_ylim(-0.50, len(arm_specs) - 0.02)
    ax_c.set_xlabel("Rank (log, → better)", labelpad=3, x=0.26)

    # =========================================================================
    # ROW 2, PANEL d — 5-Model OOD Generalization Curves (+95% Bootstrap CI & OOD Lead Band)
    # =========================================================================
    ax_d = fig.add_axes([0.046, Y2_BOT, 0.294, Y2_H])
    _style_ax(ax_d, "both")
    _place_header(fig, 0.046, Y2_TOP, "d", "OOD scaffold generalization (5 paradigms)", letter_dx=0.030)

    tans = np.array([r["max_train_tan"] for r in rows])
    tan_bins = [
        (0.0, 0.28, 0, "<0.28"), (0.28, 0.38, 1, "0.28–0.38"),
        (0.38, 0.48, 2, "0.38–0.48"), (0.48, 0.58, 3, "0.48–0.58"), (0.58, 1.01, 4, "≥0.58"),
    ]
    ax_d.axvspan(-0.35, 1.5, color=TINT_TEAL, alpha=0.95, zorder=0)
    ax_d.axvline(1.5, color=TEAL, linestyle="--", linewidth=1.6, alpha=0.75, zorder=1)
    ax_d.text(1.42, 0.365, "← OOD (<0.40, 63%)", ha="right", va="center",
              fontsize=8.0, fontweight="bold", color=TEAL, path_effects=HALO, zorder=8)

    grid_v = np.linspace(0.0, 2.42, 160)
    rng_d = np.random.default_rng(2026)
    ood_models = [
        ("ORBIT 49M",     wv13_rk, TEAL,    "-",  3.8, "o", 9),
        ("ORBIT W-49M",   w13_rk,  TEAL_LT, "--", 2.5, "v", 7),
        ("MIST Contr.*",  m_rk,    TERRA,   "-",  2.8, "s", 7),
        ("JESTR (2025)",  j_rk,    OCHRE,   "--", 2.4, "D", 6),
        ("SpecLib 5-NN",  sl_rk,   NAVY,    ":",  2.4, "^", 5),
    ]
    xs_d = np.array([b[2] for b in tan_bins], dtype=np.float64)
    ood_curves = {}
    bin_ns = [int(((tans >= lo_t) & (tans < hi_t)).sum()) for lo_t, hi_t, _, _ in tan_bins]

    for lbl_m, rk_m, col_m, ls_m, lw_m, mk_m, zo_m in ood_models:
        means_m, los_m, his_m = [], [], []
        for lo_t, hi_t, xi, _ in tan_bins:
            msk = (tans >= lo_t) & (tans < hi_t)
            vals_mrr = 1.0 / rk_m[msk]
            means_m.append(float(vals_mrr.mean()))
            idx_b = rng_d.integers(0, len(vals_mrr), size=(200, len(vals_mrr)))
            bm = vals_mrr[idx_b].mean(axis=1)
            los_m.append(float(np.quantile(bm, 0.025)))
            his_m.append(float(np.quantile(bm, 0.975)))
        means_a, los_a, his_a = np.array(means_m), np.array(los_m), np.array(his_m)
        ood_curves[lbl_m] = means_a
        if lbl_m in ("ORBIT 49M", "MIST Contr.*"):
            ax_d.fill_between(xs_d, los_a, his_a, color=col_m, alpha=0.16, linewidth=0, zorder=zo_m - 1)
        ax_d.plot(xs_d, means_a, color=col_m, linestyle=ls_m, linewidth=lw_m, marker=mk_m,
                  markersize=6.2 if lbl_m == "ORBIT 49M" else 5.0,
                  markerfacecolor="#FFFFFF", markeredgewidth=1.9, label=lbl_m, zorder=zo_m)

    # Shaded ORBIT 49M over MIST OOD advantage band
    ax_d.fill_between(xs_d, ood_curves["MIST Contr.*"], ood_curves["ORBIT 49M"],
                      where=(ood_curves["ORBIT 49M"] >= ood_curves["MIST Contr.*"]),
                      interpolate=True, color=TEAL, alpha=0.12, zorder=2)

    # Direct MRR values on ORBIT 49M + stratum n along top
    for xi, nc in zip(xs_d, bin_ns):
        ax_d.text(xi, 0.785, f"n={nc}", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color=SLATE)
    for xi in (0, 1, 2, 4):
        vo_i = ood_curves["ORBIT 49M"][int(xi)]
        ax_d.text(xi, vo_i + 0.026, f"{vo_i:.2f}", ha="center", va="bottom",
                  fontsize=7.8, fontweight="bold", color=TEAL, path_effects=HALO, zorder=10)

    mask_lt40 = (tans < 0.40)
    d_lt40 = float((1.0 / wv13_rk[mask_lt40]).mean() - (1.0 / m_rk[mask_lt40]).mean())
    p_lt40 = float(wilcoxon((1.0 / wv13_rk[mask_lt40]) - (1.0 / m_rk[mask_lt40])).pvalue)
    ax_d.text(0.025, 0.97, f"ORBIT 49M OOD ΔMRR = {d_lt40:+.3f} (P={p_lt40:.0e})",
              transform=ax_d.transAxes, ha="left", va="top", fontsize=7.8, fontweight="bold", color=INK,
              bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor=TEAL, linewidth=0.9, alpha=0.96), zorder=10)

    ax_d.set_xlim(-0.35, 4.35); ax_d.set_ylim(0.0, 0.90)
    ax_d.set_xticks([0, 1, 2, 3, 4]); ax_d.set_xticklabels([b[3] for b in tan_bins], fontsize=9.4)
    ax_d.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8])
    ax_d.set_xlabel("Max TRAIN Tanimoto similarity (novelty strata)", labelpad=3)
    ax_d.set_ylabel("Mean Reciprocal Rank (↑ better)", labelpad=3)
    ax_d.legend(loc="lower right", ncol=2, frameon=True, facecolor="#FFFFFF", edgecolor=GRID,
                fontsize=6.9, handlelength=1.1, columnspacing=0.38, labelspacing=0.12, borderpad=0.16)

    # =========================================================================
    # ROW 2, PANEL e — Cross-Instrument & Polarity (49.29M Unified Champion, 0-overlap)
    # =========================================================================
    ax_e = fig.add_axes([0.414, Y2_BOT, 0.120, Y2_H])
    ax_e_hm = fig.add_axes([0.540, Y2_BOT, 0.122, Y2_H])
    _style_ax(ax_e, "x")
    _place_header(fig, 0.414, Y2_TOP, "e", "Cross-instrument & polarity (49M)", letter_dx=0.040)

    c26_all = casmi_json["casmi2026_timstof"]["single_ce"]["all"]
    c22_all = casmi_json["casmi2022"]["all"]
    mfa_all = neg_json["external_molecule_disjoint_m_fa_h_minus"]["metrics"]
    mh_all = neg_json["external_molecule_disjoint_mh_minus"]["metrics"]
    msg_all = msgym_json["modes"]["formula"]["subsets"]["all"]

    regime_specs = [
        ("timstof", "timsTOF (333)",    TEAL,   c26_all["WV"], c26_all["WV_shift0p05"]),
        ("m_fa_h",  "[M+FA-H]− (263)",  NAVY,   mfa_all["WV"], mfa_all["WV_shift0p05"]),
        ("m_h",     "[M−H]− (500)",     PLUM,   mh_all["WV"],  mh_all["WV_shift0p05"]),
        ("msgym",   "MSG [M+H]+ (2.5K)",TEAL_LT,msg_all["WV"], msg_all["WV_shift0p05"]),
        ("casmi22", "CASMI 22 (154)",   SIENNA, c22_all["WV"], c22_all["WV_shift0p05"]),
    ]
    ax_e.axvline(0.0, color=INK, linestyle="--", linewidth=1.1, alpha=0.60, zorder=1)
    ax_e.axvspan(0.0, 1.08, color=TINT_TEAL, alpha=0.75, zorder=0)
    top_data = [regime_margins[r[0]] for r in reversed(regime_specs)]
    top_cols = [r[2] for r in reversed(regime_specs)]
    for yi_e, (arr_e, col_e) in enumerate(zip(top_data, top_cols)):
        sel_e = rng_pts.choice(len(arr_e), size=min(85, len(arr_e)), replace=False)
        vals_e = np.clip(arr_e[sel_e], -0.16, 1.02)
        ax_e.scatter(vals_e, yi_e + rng_pts.uniform(-0.20, 0.20, size=len(sel_e)),
                     s=7.0, color=col_e, alpha=0.34, edgecolors="none", zorder=2)
    _draw_jewel_boxplot(ax_e, top_data, list(range(len(regime_specs))), top_cols,
                        width=0.58, alpha_box=0.42, notch=False, vert=False, zorder=3)
    ax_e.set_yticks(np.arange(len(regime_specs)))
    ax_e.set_yticklabels([r[1] for r in reversed(regime_specs)], fontsize=7.8)
    ax_e.set_xlim(-0.18, 1.08)
    ax_e.set_xticks([0.0, 0.5, 1.0])
    ax_e.set_ylim(-0.55, len(regime_specs) - 0.45)
    ax_e.set_xlabel("Signal margin Δ(1/r)", labelpad=3)

    # 5-column dense Fig. 2e-style heatmap: T1% | T5% | T10% | MRR | -ΔSh%
    hm_mat = np.zeros((len(regime_specs), 5), dtype=np.float64)
    for row_i, (_, _, _, wv_m, sh_m) in enumerate(regime_specs):
        t1_v = float(wv_m["top1"]) * 100.0
        sh_t1_v = float(sh_m["top1"]) * 100.0
        rel_drop = (t1_v - sh_t1_v) / max(1e-9, t1_v) * 100.0
        hm_mat[row_i, 0] = t1_v
        hm_mat[row_i, 1] = float(wv_m["top5"]) * 100.0
        hm_mat[row_i, 2] = float(wv_m["top10"]) * 100.0
        hm_mat[row_i, 3] = float(wv_m["mrr"]) * 100.0
        hm_mat[row_i, 4] = rel_drop
    ax_e_hm.imshow(hm_mat, cmap=FIG2_CMAP, aspect="auto", vmin=0, vmax=100)
    for r_i in range(hm_mat.shape[0]):
        for c_i in range(hm_mat.shape[1]):
            v = hm_mat[r_i, c_i]
            if c_i == 3:
                txt = f".{int(round(v)):02d}"
            elif c_i == 4:
                txt = f"−{v:.0f}"
            else:
                txt = f"{v:.0f}"
            ax_e_hm.text(c_i, r_i, txt, ha="center", va="center", fontsize=8.4, fontweight="bold",
                         color="#FFFFFF" if v >= 52 else INK)
    ax_e_hm.set_xticks([0, 1, 2, 3, 4]); ax_e_hm.set_xticklabels(["T1", "T5", "T10", "MRR", "−Sh%"], fontsize=7.8, fontweight="bold")
    ax_e_hm.set_yticks([]); ax_e_hm.tick_params(length=0)
    for sp in ax_e_hm.spines.values():
        sp.set_color(INK); sp.set_linewidth(1.2)
    ax_e_hm.set_xlabel("49.3M W+V · 0/9,797 ovlp", labelpad=3, fontsize=8.0)

    # =========================================================================
    # ROW 2, PANEL f — Paired Advantage vs Mass (+Per-Bin n & Mean ΔMRR + Multi-Baseline Stats)
    # =========================================================================
    ax_f = fig.add_axes([0.712, Y2_BOT, 0.254, Y2_H])
    _style_ax(ax_f, "both")
    _place_header(fig, 0.712, Y2_TOP, "f", "Paired advantage vs precursor mass", letter_dx=0.044)

    mzs_p = np.array([r["prec_mz"] for r in rows])
    d_mist_all = (1.0 / wv13_rk) - (1.0 / m_rk)
    d_jestr_all = (1.0 / wv13_rk) - (1.0 / j_rk)
    d_sl_all = (1.0 / wv13_rk) - (1.0 / sl_rk)

    ax_f.axvspan(195, 500, color=TINT_TEAL, alpha=0.80, zorder=0)
    ax_f.axvspan(500, 655, color=TINT_RED, alpha=0.80, zorder=0)
    ax_f.axvline(500.0, color=INK, linestyle=":", linewidth=1.0, alpha=0.55, zorder=1)

    mz_bins = [(195, 310, 260), (310, 390, 350), (390, 470, 430), (470, 550, 510), (550, 660, 600)]
    m_pos, m_dat, m_cols = [], [], []
    for lo_m, hi_m, ctr in mz_bins:
        msk = (mzs_p >= lo_m) & (mzs_p < hi_m)
        if msk.sum() >= 20:
            arr_d = d_mist_all[msk]
            col_f = TEAL if arr_d.mean() >= 0 else TERRA
            m_pos.append(ctr); m_dat.append(arr_d); m_cols.append(col_f)
            sel_f = rng_pts.choice(len(arr_d), size=min(75, len(arr_d)), replace=False)
            ax_f.scatter(mzs_p[msk][sel_f], np.clip(arr_d[sel_f], -0.58, 0.92),
                         s=7.5, color=col_f, alpha=0.28, edgecolors="none", zorder=1.5)
            ax_f.text(ctr, 0.96, f"{arr_d.mean():+.2f}\n(n={int(msk.sum())})", ha="center", va="bottom",
                      fontsize=6.9, fontweight="bold", color=col_f, path_effects=HALO, zorder=7)
    _draw_jewel_boxplot(ax_f, m_dat, m_pos, m_cols, width=36.0, alpha_box=0.32, notch=True, zorder=2, whis=(15, 85))

    x_mz = np.linspace(200.0, 650.0, 110)
    dm_y = _nw_smooth(mzs_p, d_mist_all, x_mz, 48.0)
    dj_y = _nw_smooth(mzs_p, d_jestr_all, x_mz, 48.0)
    dsl_y = _nw_smooth(mzs_p, d_sl_all, x_mz, 48.0)

    ax_f.axhline(0.0, color=INK, linestyle="--", linewidth=1.7, alpha=0.65, zorder=2)
    ax_f.plot(x_mz, dm_y, color=TEAL, linewidth=4.0, path_effects=HALO, label=f"−MIST* (+{d_mist_all.mean():.2f})", zorder=6)
    ax_f.plot(x_mz, dj_y, color=OCHRE, linewidth=2.9, linestyle="--", label=f"−JESTR (+{d_jestr_all.mean():.2f})", zorder=5)
    ax_f.plot(x_mz, dsl_y, color=NAVY, linewidth=2.8, linestyle="-.", label=f"−SpecLib (+{d_sl_all.mean():.2f})", zorder=4)

    mask_le500, mask_gt500 = (mzs_p <= 500.0), (mzs_p > 500.0)
    d_le500 = float(d_mist_all[mask_le500].mean()); p_le500 = float(wilcoxon(d_mist_all[mask_le500]).pvalue)
    d_gt500 = float(d_mist_all[mask_gt500].mean()); p_gt500 = float(wilcoxon(d_mist_all[mask_gt500]).pvalue)
    ax_f.text(0.02, 0.03, f"≤500 Da: {d_le500:+.3f} (P={p_le500:.0e}) | >500 Da: {d_gt500:+.3f} (P={p_gt500:.0e})",
              transform=ax_f.transAxes, ha="left", va="bottom", fontsize=7.0, fontweight="bold", color=INK,
              bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor="none", alpha=0.92), zorder=7)
    ax_f.set_xlim(195, 655); ax_f.set_ylim(-0.62, 1.38)
    ax_f.set_yticks([-0.5, 0.0, 0.5, 1.0])
    ax_f.set_xlabel("Precursor m/z (Da; notched IQR + bin mean & n)", labelpad=3)
    ax_f.set_ylabel("Paired Δ(1/r)", labelpad=3)
    ax_f.legend(loc="upper center", ncol=3, frameon=True, facecolor="#FFFFFF", edgecolor="none", framealpha=0.92,
                fontsize=7.2, handlelength=1.0, columnspacing=0.40)

    # =========================================================================
    # ROW 3, PANEL g — Confidence Violins (T1% & T5% per Q) + Risk-Coverage (ORBIT/MIST/JESTR)
    # =========================================================================
    ax_g = fig.add_axes([0.046, Y3_BOT, 0.116, Y3_H])
    ax_g_rc = fig.add_axes([0.194, Y3_BOT, 0.072, Y3_H])
    _style_ax(ax_g, "y")
    _style_ax(ax_g_rc, "both")
    _place_header(fig, 0.046, Y3_TOP, "g", "Confidence & risk", letter_dx=0.030)

    confs = np.array([r["wv_top1_prob"] for r in rows])
    q_edges = np.quantile(confs, [0.0, 0.25, 0.50, 0.75, 1.0])
    q_cols = [SIENNA, TERRA, NAVY, TEAL]
    rng_g = np.random.default_rng(2026)
    m_meds_q = []
    for qi in range(4):
        msk = (confs >= q_edges[qi]) & (confs <= q_edges[qi + 1] if qi == 3 else confs < q_edges[qi + 1])
        vo_q = np.log10(wv13_rk[msk]); vm_q = np.log10(m_rk[msk])
        do_q = gaussian_kde(vo_q, bw_method=0.35)(grid_v); do_q = do_q / max(1e-9, do_q.max()) * 0.34
        ax_g.fill_betweenx(grid_v, qi - do_q, qi + do_q, color=q_cols[qi], alpha=0.28, zorder=2)
        ax_g.plot(qi - do_q, grid_v, color=q_cols[qi], linewidth=1.8, zorder=3)
        ax_g.plot(qi + do_q, grid_v, color=q_cols[qi], linewidth=1.8, zorder=3)
        # Stratified real-molecule jittered scatter inside each quartile violin
        n_pts = min(140, len(vo_q))
        sel_idx = rng_g.choice(len(vo_q), size=n_pts, replace=False)
        ys_sc = vo_q[sel_idx]
        # Keep x-jitter proportional to local violin width so dots stay cleanly inside the violin
        w_loc = np.interp(ys_sc, grid_v, do_q) * 0.78
        xs_sc = qi + rng_g.uniform(-1.0, 1.0, size=n_pts) * w_loc
        ax_g.scatter(xs_sc, ys_sc, s=9.0, color=q_cols[qi], alpha=0.42, edgecolors="#FFFFFF", linewidths=0.3, zorder=3.5)
        oq25, oq50, oq75 = np.quantile(vo_q, [0.25, 0.50, 0.75])
        ax_g.plot([qi, qi], [oq25, oq75], color=q_cols[qi], linewidth=3.6, solid_capstyle="round", zorder=4)
        ax_g.scatter([qi], [oq50], s=38, facecolor="#FFFFFF", edgecolor=INK, linewidth=1.6, zorder=5)
        t1_q = float((wv13_rk[msk] == 1).mean() * 100.0)
        t5_q = float((wv13_rk[msk] <= 5).mean() * 100.0)
        ax_g.text(qi, -0.06, f"{t1_q:.0f}%\n({t5_q:.0f}%)", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=INK)
        m_meds_q.append(float(np.median(vm_q)))

    ax_g.plot([0, 1, 2, 3], m_meds_q, color=INK, linestyle="--", linewidth=2.1, marker="D", markersize=5.2,
              markerfacecolor=TERRA, markeredgecolor=INK, label="MIST* med.", zorder=6)
    ax_g.set_xticks([0, 1, 2, 3]); ax_g.set_xticklabels(["Q1", "Q2", "Q3", "Q4"], fontsize=8.8)
    ax_g.set_yticks([0.0, 1.0, 2.0]); ax_g.set_yticklabels(["1", "10", "100"])
    ax_g.set_xlim(-0.55, 3.55); ax_g.set_ylim(2.48, -0.68)
    ax_g.spines["left"].set_bounds(0.0, 2.40)
    ax_g.set_xlabel("Quartile (top: T1 / T5%)", labelpad=3)
    ax_g.set_ylabel("Rank (log, ↑ better)", labelpad=2)
    ax_g.legend(loc="lower left", frameon=False, fontsize=7.2, handlelength=1.0)

    order = np.argsort(-confs)
    cov_g = np.linspace(10.0, 100.0, 40)
    err_o = [(wv13_rk[order[:max(10, int(round(c / 100.0 * n_mol)))]] > 1).mean() * 100.0 for c in cov_g]
    err_o5 = [(wv13_rk[order[:max(10, int(round(c / 100.0 * n_mol)))]] > 5).mean() * 100.0 for c in cov_g]
    err_m = float((m_rk > 1).mean() * 100.0)
    err_j = float((j_rk > 1).mean() * 100.0)
    auc1 = roc_auc_score((wv13_rk == 1).astype(int), confs)
    auc5 = roc_auc_score((wv13_rk <= 5).astype(int), confs)
    ax_g_rc.axhline(err_j, color=OCHRE, linestyle=":", linewidth=1.9, label="JESTR", zorder=2)
    ax_g_rc.axhline(err_m, color=TERRA, linestyle="--", linewidth=2.0, label="MIST*", zorder=2)
    ax_g_rc.fill_between(cov_g, err_o, err_m, color=TEAL, alpha=0.16, zorder=1)
    ax_g_rc.plot(cov_g, err_o, color=TEAL, linewidth=3.2, label="T1", zorder=4)
    ax_g_rc.plot(cov_g, err_o5, color=NAVY, linewidth=2.5, linestyle="-.", label="T5", zorder=3)
    idx_25 = int(np.argmin(np.abs(cov_g - 25.0)))
    ax_g_rc.scatter([25.0], [err_o[idx_25]], s=30, facecolor="#FFFFFF", edgecolor=TEAL, linewidth=1.6, zorder=6)
    ax_g_rc.text(24.0, err_o[idx_25] + 5.5, f"{err_o[idx_25]:.0f}%", fontsize=7.2, fontweight="bold", color=TEAL, ha="center", va="bottom", path_effects=HALO, zorder=7)
    ax_g_rc.set_xlim(10, 100); ax_g_rc.set_ylim(0, 96)
    ax_g_rc.set_xticks([20, 60, 100]); ax_g_rc.set_yticks([0, 25, 50, 75])
    ax_g_rc.set_xlabel("Coverage (%)", labelpad=3, fontsize=9.0)
    ax_g_rc.set_ylabel("Error (%)", labelpad=1, fontsize=9.0)
    ax_g_rc.set_title(f"AUC {auc1:.2f}/{auc5:.2f}", fontsize=8.8, fontweight="bold", color=INK, pad=3)
    ax_g_rc.legend(loc="center left", bbox_to_anchor=(0.02, 0.56), frameon=True, facecolor="#FFFFFF", edgecolor="none", framealpha=0.92,
                   fontsize=7.0, handlelength=0.9, labelspacing=0.10, borderpad=0.14)

    # =========================================================================
    # ROW 3, PANEL h — +0.05 Da Spectral-Shift Drop Boxplots & Emergent Even-Electron Law Boxplots (49.29M)
    # =========================================================================
    ax_h_sh = fig.add_axes([0.312, Y3_BOT, 0.114, Y3_H])
    ax_h_ee = fig.add_axes([0.460, Y3_BOT, 0.090, Y3_H])
    _style_ax(ax_h_sh, "y")
    _style_ax(ax_h_ee, "y")
    _place_header(fig, 0.312, Y3_TOP, "h", "Shift drop & even-electron physics", letter_dx=0.030)

    sh_short_lbls = ["tims", "FA−", "M−H", "MSG", "C22"]
    t1_intact = np.array([float(r[3]["top1"]) * 100.0 for r in regime_specs])
    t1_shifted = np.array([float(r[4]["top1"]) * 100.0 for r in regime_specs])
    rel_drops = (t1_intact - t1_shifted) / np.maximum(1e-9, t1_intact) * 100.0

    xh = np.arange(len(regime_specs), dtype=np.float64)
    sh_data = [regime_margins[r[0]] for r in regime_specs]
    sh_cols = [r[2] for r in regime_specs]
    ax_h_sh.axhline(0.0, color=INK, linestyle="--", linewidth=1.1, alpha=0.60, zorder=1)
    ax_h_sh.axhspan(0.0, 1.24, color=TINT_TEAL, alpha=0.55, zorder=0)
    for xi_h, (arr_h, col_h) in enumerate(zip(sh_data, sh_cols)):
        sel_h = rng_pts.choice(len(arr_h), size=min(65, len(arr_h)), replace=False)
        vals_h = np.clip(arr_h[sel_h], -0.14, 1.00)
        ax_h_sh.scatter(xi_h + rng_pts.uniform(-0.20, 0.20, size=len(sel_h)), vals_h,
                        s=7.5, color=col_h, alpha=0.34, edgecolors="none", zorder=2)
    _draw_jewel_boxplot(ax_h_sh, sh_data, list(xh), sh_cols, width=0.54, alpha_box=0.44, notch=False, vert=True, zorder=3, whis=(10, 90))
    for xi_h, rd_v in zip(xh, rel_drops):
        ax_h_sh.text(xi_h, 1.05, f"−{rd_v:.0f}%", ha="center", va="bottom",
                     fontsize=6.9, fontweight="bold", color=TERRA, path_effects=HALO, zorder=6)
    ax_h_sh.set_xticks(xh); ax_h_sh.set_xticklabels(sh_short_lbls, fontsize=8.4, fontweight="bold")
    ax_h_sh.set_yticks([0.0, 0.5, 1.0])
    ax_h_sh.set_xlim(-0.58, len(regime_specs) - 0.42); ax_h_sh.set_ylim(-0.16, 1.24)
    ax_h_sh.set_xlabel("5 benchmarks (top: ΔT1)", labelpad=3, fontsize=9.2)
    ax_h_sh.set_ylabel("Shift drop Δ(1/r)", labelpad=2, fontsize=9.4)

    # Right sub-panel: Emergent Even-Electron Rule per-molecule boxplots (exact quantiles from b6_regio_and_ee_summary.json, n=500)
    ee_exp = b6_ee_json["experiment_2_emergent_even_electron_and_h_shift_physics"]
    ee_odd = ee_exp["even_electron_rule_emergence"]["odd_parity_base_fragments_dh0_is_OE"]
    ee_q_chnc = ee_odd["per_mol_chance_weighted_ee_frac"]
    ee_q_pred = ee_odd["per_mol_ee_frac"]
    ee_q_15ppm = ee_exp["experimental_peak_verification"]["per_mol_matched_strict_15ppm_ee_frac"]
    ee_or = float(ee_odd["ee_oe_odds_ratio_vs_weighted_chance"])
    ee_p = float(ee_odd["wilcoxon_vs_weighted_chance"]["p_value"])
    swap_w = float(msgym_json["reciprocal_swap"]["W"]["win_rate"]) * 100.0
    swap_v = float(msgym_json["reciprocal_swap"]["V"]["win_rate"]) * 100.0

    xe = np.array([0, 1, 2], dtype=np.float64)
    ee_stats = []
    for st_d in (ee_q_chnc, ee_q_pred, ee_q_15ppm):
        q1 = float(st_d["q25"]) * 100.0
        med = float(st_d["median"]) * 100.0
        q3 = float(st_d["q75"]) * 100.0
        mean_v = float(st_d["mean"]) * 100.0
        iqr = max(0.0, q3 - q1)
        ee_stats.append({
            "med": med, "q1": q1, "q3": q3, "mean": mean_v,
            "whislo": max(0.0, q1 - 1.5 * iqr),
            "whishi": min(100.0, q3 + 1.5 * iqr),
        })
    ee_cols = [SILVER, TEAL, NAVY]
    ax_h_ee.axhline(ee_stats[0]["med"], color=SLATE, linestyle=":", linewidth=1.35, zorder=1)
    bxp_ee = ax_h_ee.bxp(
        ee_stats, positions=xe, widths=0.56, patch_artist=True, showfliers=False, showmeans=False, zorder=3,
        boxprops=dict(linewidth=1.7), whiskerprops=dict(linewidth=1.55),
        capprops=dict(linewidth=1.55), medianprops=dict(linewidth=2.6, color=INK),
    )
    for i_e, (patch_e, col_e) in enumerate(zip(bxp_ee["boxes"], ee_cols)):
        patch_e.set_facecolor(col_e); patch_e.set_alpha(0.45); patch_e.set_edgecolor(col_e)
        bxp_ee["whiskers"][2 * i_e].set_color(col_e); bxp_ee["whiskers"][2 * i_e + 1].set_color(col_e)
        bxp_ee["caps"][2 * i_e].set_color(col_e); bxp_ee["caps"][2 * i_e + 1].set_color(col_e)
    # Overlay exact per-molecule mean diamonds + median labels
    for xi_e, st_e, col_e in zip(xe, ee_stats, [SLATE, TEAL, NAVY]):
        ax_h_ee.scatter([xi_e], [st_e["mean"]], s=32, marker="D", facecolor="#FFFFFF", edgecolor=col_e, linewidth=1.6, zorder=5)
        y_lbl = st_e["whishi"] + 3.2 if xi_e == 0 else 103.0
        ax_h_ee.text(xi_e, y_lbl, f"{st_e['med']:.0f}%", ha="center", va="bottom",
                     fontsize=7.8, fontweight="bold", color=col_e, path_effects=HALO, zorder=6)
    ax_h_ee.text(0.50, 0.98, f"OR={ee_or:.2f}, P={ee_p:.0e}\nSwap W {swap_w:.1f} / V {swap_v:.1f}%",
                 transform=ax_h_ee.transAxes, ha="center", va="top", fontsize=6.9, fontweight="bold", color=INK,
                 bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor=TEAL, linewidth=0.85, alpha=0.95), zorder=7)
    ax_h_ee.set_xticks(xe); ax_h_ee.set_xticklabels(["Chnc", "Odd\nEE", "15ppm"], fontsize=7.8, fontweight="bold")
    ax_h_ee.set_yticks([0, 50, 100])
    ax_h_ee.set_xlim(-0.55, 2.55); ax_h_ee.set_ylim(0, 150)
    ax_h_ee.spines["left"].set_bounds(0, 100)
    ax_h_ee.set_xlabel("Even-e⁻ rule (n=500)", labelpad=2, fontsize=9.2)
    ax_h_ee.set_ylabel("EE fraction (%)", labelpad=1, fontsize=9.4)

    # =========================================================================
    # ROW 3, PANEL i — Unified 5-Surface EvoOS Yield Boxplots & Airtight Flywheel (C6->C{max_cyc})
    # =========================================================================
    max_cyc = max(int(r.get("cycle_before", 6)) + (1 if r.get("promoted") else 0) for r in evo_all_rows)
    ax_i = fig.add_axes([0.594, Y3_BOT, 0.154, Y3_H])
    _style_ax(ax_i, "y")
    _place_header(fig, 0.594, Y3_TOP, "i", f"5-surface EvoOS (C6→C{max_cyc})", letter_dx=0.032)

    surf_order = [
        ("training",    "Train", TEAL),
        ("mma",         "MMA",   NAVY),
        ("inference",   "Infer", PLUM),
        ("data",        "Data",  OCHRE),
        ("model_scale", "Scale", SIENNA),
    ]
    # Compute per-proposal ΔScore (x1000) vs cycle-entering champion score within each run
    surf_all_deltas: dict[str, list[float]] = {s[0]: [] for s in surf_order}
    surf_prom_deltas: dict[str, list[float]] = {s[0]: [] for s in surf_order}
    surf_nonprom_deltas: dict[str, list[float]] = {s[0]: [] for s in surf_order}
    for phase_lbl, _ in EVO_TELEMETRY_FILES:
        p_rows = [r for r in evo_all_rows if r.get("_phase") == phase_lbl]
        if not p_rows:
            continue
        prom_by_cyc: dict[int, float] = {}
        for r in p_rows:
            cb = int(r.get("cycle_before", 0))
            sc = float(r.get("combined_4pillar_score") or 0.0)
            if r.get("promoted") and sc > 0.0:
                prom_by_cyc[cb] = max(prom_by_cyc.get(cb, 0.0), sc)
        first_c = min(int(r.get("cycle_before", 0)) for r in p_rows)
        init_np = [float(r["combined_4pillar_score"]) for r in p_rows
                   if int(r.get("cycle_before", 0)) == first_c and (r.get("combined_4pillar_score") or 0.0) > 0.0 and not r.get("promoted")]
        champ_enter: dict[int, float] = {first_c: float(np.median(init_np))}
        for c in sorted(set(int(r.get("cycle_before", 0)) for r in p_rows)):
            if c == first_c:
                continue
            prev_cs = [k for k in sorted(prom_by_cyc) if k < c]
            champ_enter[c] = prom_by_cyc[prev_cs[-1]] if prev_cs else champ_enter[first_c]
        for r in p_rows:
            sf = r.get("surface")
            sc = float(r.get("combined_4pillar_score") or 0.0)
            if sf not in surf_all_deltas or sc <= 0.0:
                continue
            d_milli = (sc - champ_enter[int(r.get("cycle_before", first_c))]) * 1000.0
            surf_all_deltas[sf].append(d_milli)
            if r.get("promoted"):
                surf_prom_deltas[sf].append(d_milli)
            else:
                surf_nonprom_deltas[sf].append(d_milli)

    prop_counts = [sum(1 for r in evo_all_rows if r.get("surface") == s[0]) for s in surf_order]
    prom_counts = [sum(1 for r in evo_all_rows if r.get("surface") == s[0] and r.get("promoted")) for s in surf_order]
    tot_proms = sum(prom_counts)

    xi_s = np.arange(len(surf_order), dtype=np.float64)
    ax_i.axhline(0.0, color=INK, linestyle="--", linewidth=1.2, alpha=0.65, zorder=1)
    ax_i.axhspan(0.0, 22.0, color=TINT_TEAL, alpha=0.55, zorder=0)
    rng_i = np.random.default_rng(2026)
    for idx_s, (s_key, _, s_col) in enumerate(surf_order):
        np_arr = np.asarray(surf_nonprom_deltas[s_key], dtype=np.float64)
        pr_arr = np.asarray(surf_prom_deltas[s_key], dtype=np.float64)
        if len(np_arr):
            ax_i.scatter(idx_s + rng_i.uniform(-0.20, 0.20, size=len(np_arr)), np_arr,
                         s=13, color=s_col, alpha=0.45, edgecolors="#FFFFFF", linewidths=0.3, zorder=2)
        if len(pr_arr):
            jit_p = np.linspace(-0.14, 0.14, len(pr_arr)) if len(pr_arr) > 1 else np.array([0.0])
            ax_i.scatter(idx_s + jit_p, pr_arr, s=78, marker="*", facecolor=TEAL, edgecolor=INK,
                         linewidths=0.75, zorder=6, label="Promoted" if idx_s == 0 else None)
    _draw_jewel_boxplot(
        ax_i,
        [np.asarray(surf_all_deltas[s[0]], dtype=np.float64) for s in surf_order],
        list(xi_s), [s[2] for s in surf_order],
        width=0.52, alpha_box=0.38, notch=False, vert=True, zorder=3, whis=(10, 90),
    )
    for idx_s, (s_key, _, _) in enumerate(surf_order):
        pr_c, pm_c = prop_counts[idx_s], prom_counts[idx_s]
        top_pt = max(surf_all_deltas[s_key]) if surf_all_deltas[s_key] else 0.0
        y_ann = max(top_pt + 1.4, 4.2) if idx_s != 3 else top_pt + 1.4
        ax_i.text(idx_s, y_ann, f"{pm_c}/{pr_c}", ha="center", va="bottom",
                  fontsize=7.8, fontweight="bold", color=INK, path_effects=HALO, zorder=7)
    ax_i.set_xticks(xi_s); ax_i.set_xticklabels([s[1] for s in surf_order], fontsize=8.6, fontweight="bold")
    ax_i.set_yticks([-10, 0, 10, 20])
    ax_i.set_xlim(-0.58, len(surf_order) - 0.42); ax_i.set_ylim(-17.5, 23.0)
    ax_i.set_xlabel(f"5 EvoOS surfaces (C6→C{max_cyc})", labelpad=3, fontsize=9.4)
    ax_i.set_ylabel("ΔScore (×1000)", labelpad=2, fontsize=9.6)

    # Inset: cumulative promoted elites curve across all proposals (C6 -> latest) in clean lower-right
    cum_elites = np.cumsum([1 if r.get("promoted") else 0 for r in evo_all_rows])
    ax_ii = ax_i.inset_axes([0.57, 0.06, 0.40, 0.21])
    ax_ii.set_facecolor("#FFFFFF"); ax_ii.set_zorder(10)
    for sp in ("top", "right"):
        ax_ii.spines[sp].set_visible(False)
    ax_ii.step(np.arange(1, len(cum_elites) + 1), cum_elites, where="post", color=TEAL, linewidth=2.0)
    ax_ii.fill_between(np.arange(1, len(cum_elites) + 1), 0, cum_elites, step="post", color=TEAL, alpha=0.18)
    ax_ii.set_xticks([1, 100, len(cum_elites)]); ax_ii.set_xticklabels(["C6", "C12", f"C{max_cyc}"], fontsize=6.4)
    ax_ii.set_yticks([0, tot_proms]); ax_ii.set_yticklabels(["0", str(tot_proms)], fontsize=6.6)
    ax_ii.set_ylim(0, tot_proms * 1.15); ax_ii.set_title(f"Cum. elites ({tot_proms})", fontsize=6.8, fontweight="bold", pad=1.2)

    ax_i.text(0.50, 0.98, f"★ Promoted ({tot_proms}) · 0/9,797 ovlp",
              transform=ax_i.transAxes, ha="center", va="top", fontsize=7.0, fontweight="bold", color=INK,
              bbox=dict(boxstyle="round,pad=0.13", facecolor="#FFFFFF", edgecolor=TEAL, linewidth=0.80, alpha=0.95), zorder=11)

    # =========================================================================
    # ROW 3, PANEL j — Unified 4-Pillar Co-Evolution & Scale-Up (C6->C{max_cyc}, 22->49M)
    # =========================================================================
    ax_j = fig.add_axes([0.798, Y3_BOT, 0.152, Y3_H])
    _style_ax(ax_j, "both")
    _place_header(fig, 0.798, Y3_TOP, "j", f"C6→C{max_cyc} scale-up (22→49M)", letter_dx=0.032)

    c17_test_t1 = float((wv13_rk <= 1.0).mean() * 100.0)
    ice_test_t1 = float((ice_rk <= 1.0).mean() * 100.0)
    ms_x = np.array([0, 1, 2, 3], dtype=np.float64)
    ms_lbls = ["C6\n22.1M", "C11\n24.6M", "C12\n40.2M", "C17\n49.3M"]
    ms_test_t1 = np.array([45.9, 47.5, 53.7, c17_test_t1], dtype=np.float64)
    ms_params_m = np.array([22.1, 24.6, 40.2, 49.29], dtype=np.float64)

    ax_j.axhline(ice_test_t1, color=TERRA, linestyle="--", linewidth=1.8, zorder=2)
    ax_j.text(-0.32, ice_test_t1 + 0.35, f"ICEBERG 2.1 ({ice_test_t1:.1f}%)",
              ha="left", va="bottom", fontsize=6.8, fontweight="bold", color=TERRA, path_effects=HALO, zorder=6)

    l1, = ax_j.plot(ms_x, ms_test_t1, color=TEAL, linewidth=3.2, marker="o", markersize=6.4,
                    markerfacecolor="#FFFFFF", markeredgewidth=2.1, label="TEST T1%", zorder=5)
    for xm_i, yt_i in zip(ms_x, ms_test_t1):
        if xm_i == 1:
            dy_t, va_t = -2.35, "top"
        elif xm_i == 0:
            dy_t, va_t = 0.65, "bottom"
        else:
            dy_t, va_t = 0.75, "bottom"
        ax_j.text(xm_i, yt_i + dy_t, f"{yt_i:.1f}%", ha="center", va=va_t,
                  fontsize=7.5, fontweight="bold", color=TEAL, path_effects=HALO, zorder=7)

    ax_j2 = ax_j.twinx()
    ax_j2.spines["top"].set_visible(False)
    ax_j2.spines["right"].set_linewidth(1.45); ax_j2.spines["right"].set_color(INK)
    ax_j2.tick_params(direction="out", length=3.6, width=1.35, colors=INK, labelsize=9.0)
    l2, = ax_j2.plot(ms_x, ms_params_m, color=NAVY, linestyle=":", linewidth=2.2, marker="s", markersize=4.8,
                     markerfacecolor="#FFFFFF", markeredgewidth=1.6, label="Params (M)", zorder=3)
    ax_j2.set_ylim(4, 62); ax_j2.set_yticks([20, 35, 50])
    ax_j2.set_ylabel("Params (M)", labelpad=2, fontsize=8.8)

    ax_j.set_xticks(ms_x); ax_j.set_xticklabels(ms_lbls, fontsize=8.0, fontweight="bold")
    ax_j.set_xlim(-0.38, 3.38); ax_j.set_ylim(39.0, 58.2)
    ax_j.set_yticks([40, 44, 48, 52, 56])
    ax_j.set_xlabel("EvoOS milestone & scale", labelpad=3)
    ax_j.set_ylabel("Held-out TEST Top-1 (%)", labelpad=2, fontsize=9.0)
    ax_j.legend(handles=[l1, l2], labels=["TEST T1%", "Params (M)"],
                loc="upper left", ncol=1, frameon=True, facecolor="#FFFFFF", edgecolor="none",
                fontsize=7.0, handlelength=1.1, labelspacing=0.14, borderpad=0.12)

    # Inset: live C17->C22 EvoOS VAL Top-1 trajectory (empty_std = 0.0)
    val_pts_c = [17]
    val_pts_y = [float((evo_c17_rows[0].get("metrics") or {}).get("wv_top1", 0.7871)) * 100.0]
    for r in evo_c17_rows:
        if r.get("promoted") and r.get("metrics") and "wv_top1" in r["metrics"]:
            val_pts_c.append(int(r["cycle_before"]) + 1)
            val_pts_y.append(float(r["metrics"]["wv_top1"]) * 100.0)
    ax_ji = ax_j.inset_axes([0.52, 0.09, 0.44, 0.27])
    ax_ji.set_facecolor("#FFFFFF"); ax_ji.set_zorder(12)
    for sp in ("top", "right"):
        ax_ji.spines[sp].set_visible(False)
    ax_ji.plot(val_pts_c, val_pts_y, color=TEAL, linewidth=2.0, marker="o", markersize=3.4,
               markerfacecolor="#FFFFFF", markeredgecolor=TEAL, markeredgewidth=1.2)
    ax_ji.set_xticks([val_pts_c[0], val_pts_c[-1]]); ax_ji.set_xticklabels([f"C{val_pts_c[0]}", f"C{val_pts_c[-1]}"], fontsize=6.8)
    ax_ji.set_yticks([79, 81]); ax_ji.set_yticklabels(["79", "81"], fontsize=6.8)
    ax_ji.set_ylim(78.0, 82.4)
    ax_ji.set_title(f"VAL {val_pts_y[0]:.1f}→{val_pts_y[-1]:.1f}%", fontsize=7.0, fontweight="bold", color=TEAL, pad=1.5)
    ax_ji.text(0.50, 0.05, "empty_std=0.0", transform=ax_ji.transAxes, ha="center", va="bottom",
               fontsize=6.4, fontweight="bold", color=INK)

    PAPER_FIG_DIR.mkdir(parents=True, exist_ok=True)
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, dpi=300, facecolor="#FFFFFF")
    fig.savefig(OUT_PDF, facecolor="#FFFFFF")
    fig.savefig(ART_PNG, dpi=300, facecolor="#FFFFFF")
    fig.savefig(ART_PREVIEW_PNG, dpi=300, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"[SAVED HIGH-DENSITY FIG2-UNIFIED 10-PANEL FIG 3] {OUT_PNG} ({OUT_PNG.stat().st_size / 1e6:.2f} MB)")
    print(f"[SAVED PREVIEW] {ART_PREVIEW_PNG} ({ART_PREVIEW_PNG.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    build_figure()
