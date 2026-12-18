# ORBIT-MS Unified v1b Master Results Report (2026-12-18)

> **100% Disk-Verified, Single-Checkpoint Report** — Generated directly from `ORBIT_MS_UNIFIED_V1B_MASTER_LEDGER.json`.

## 1. Unified Architecture & Compliance Gate (B0)
- **Model**: `OrbitFoundationWGVMMA` (`d = 320`, `22,138,930` parameters / `22.14M`)
- **Checkpoint**: `/aaa/fionafyang/buddy1/whaleywang/orbit-ms-worktrees/evo-os-main/outputs/unified_wgv_mma_v1b/orbit_unified_wgv_mma_v1.pt` (Epoch `14`, `sha256=5cde5906b75d6967...`, `fusion_alpha=0.165429`)
- **Zero-Leakage Audit**: `overlap_train_forbidden = 0`, `overlap_decoys_forbidden = 0`, `overlap_mma_forbidden = 0`
- **Zero-Prior-Shortcut Audit**: `empty_std_W = 0.00`, `empty_std_V = 0.00`, `empty_std_WV = 0.00`, `max_abs_V_empty = 0.00`

## 2. MassSpecGym 256-Way Retrieval (`n = 2,522` Official Test Molecules)
- **Formula-Supplied (All `n=2,522`)**: **Top-1 45.92%** | Top-5 78.87% | Top-10 86.95% | MRR 0.6046 | Median Rank 2.0
  - Prior-Free `V` alone: Top-1 45.72%, Top-5 78.51%, MRR 0.6036; Forward Physics `W` alone: Top-1 34.46%, MRR 0.5006
  - `+0.05 Da` anti-shortcut shift collapse: Top-1 drops to 2.26% (**-95.1%** relative)
  - Clean OOD (`MCES < 10`, `n=1948`): **Top-1 49.33%**, Top-5 81.88%, Top-10 89.07%, MRR 0.6363
  - Unfiltered All-Spectra (`n=14,062` spectra across `2,897` molecules): Molecule-Macro Top-1 **46.04%** (MRR 0.6071); Spectrum-Micro Top-1 36.09%
  - Paired Wilcoxon vs baselines: rank-tied with retrieval-only ICEBERG 2.1 (`p_rank = 0.697`), beating FIORA* (`+5.39 pp`, `p = 4.21e-13`), MIST* (`+23.63 pp`, `p = 7.60e-126`), JESTR (`+34.22 pp`, `p = 6.66e-230`). BH-FDR: **34/39** tests `< 0.05`.
- **Mass-Based Formula-Free (All `n=2,522`)**: **Top-1 63.16%** | Top-5 83.66% | Top-10 87.87% | MRR 0.7250 | Median Rank 1.0
  - Clean OOD (`MCES < 10`, `n=1948`): **Top-1 66.38%**, MRR 0.7518
  - `+0.05 Da` anti-shortcut shift collapse: Top-1 drops to 1.67% (**-97.4%** relative)

## 3. Cross-Instrument & Cross-Polarity Generalization
- **Enveda CASMI 2026 `timsTOF` (`n=333`)**: Single-CE WV Top-1 **41.44%**, V Top-5 **61.86%**, V Top-10 **74.17%**, V MRR **0.5165** (Median Rank 2.0); `+0.05 Da` collapse **-99.3%**
- **CASMI 2022 (`n=154`)**: WV Top-1 **30.52%**, Top-5 57.79%, Top-10 72.73%, MRR 0.4410; `+0.05 Da` collapse **-91.5%**
- **Zero-Shot Cross-Polarity `[M-H]-` (`n=500`)**: WV Top-1 **39.00%**, Top-5 64.60%, MRR **0.5112** (`+0.05 Da` collapse -89.7%)
- **Zero-Shot Cross-Polarity `[M+FA-H]-` (`n=263`)**: V Top-1 **42.21%**, Top-5 **71.10%**, MRR **0.5581** (`+0.05 Da` collapse -74.8%)

## 4. Analog Search, Twin Regioisomers, Even-Electron Physics & Conformal RCPS
- **Out-of-Library Analog Search (`n=2,522`)**: WV Top-1 Tan **0.3338**, Top-5 Max Tan **0.4344**, V Top-10 Max Tan **0.4630**, Hit@Tan>=0.60 **36.36%** (WV 36.40%)
- **Twin Regioisomer Extreme Stress (`MaxDecoyTan >= 0.95`, `n=32`)**: ORBIT Unified WV Top-1 **15.62%** vs ICEBERG 2.1 9.38% (**+6.24 pp**); Top-10 71.88% vs ICEBERG 2.1 68.75%
- **Emergent Even-Electron Rule (`n=500`)**: Odd-parity fragments EE fraction **82.60%** (`2.065x`, `OR = 7.12`, `p = 7.64e-83`); strict 15-ppm matched EE fraction **94.12%**
- **Strictly Blind Conformal RCPS (`n=2,522`)**: Top-1 accuracy scales from **45.92%** (100% cov) → **64.31%** (50% cov) → **84.13%** (20% cov) → **90.48%** (10% cov), **AUROC = 0.7524**
- **Reciprocal Swap (`n=146` pairs)**: `W` win rate **86.30%** (`p = 9.1e-22`), `V` win rate **84.93%** (`p = 4.4e-22`)

## 5. Unified `W-G-V-MMA` EvoOS E1–E6 Live Telemetry (`n = 512` Molecule-Disjoint Referee)
| Arm | Gen-0 Score | Best Score | Delta | Stage 1/2/3 Passed | Promoted Elites | Caught Reward Hacks |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `best_of_n_seed42` | 0.66753 | 0.68565 | +0.01812 | 12/12/5 | 2 | 7 |
| `full_evo_os_seed42` | 0.66753 | 0.66863 | +0.00110 | 1/1/1 | 1 | 0 |
| `no_forensics_seed42` | 0.66753 | 0.67727 | +0.00974 | 6/6/4 | 2 | 2 |
| `random_mutation_seed42` | 0.66753 | 0.68925 | +0.02172 | 20/16/8 | 3 | 8 |
| `random_mutation_seed43` | 0.67143 | 0.71195 | +0.04052 | 20/18/13 | 5 | 5 |
| `seed_extra_train_seed42` | 0.66753 | 0.69706 | +0.02953 | 5/5/1 | 1 | 0 |
| `single_pillar_g_seed42` | 0.66753 | 0.66753 | +0.00000 | 3/3/3 | 0 | 0 |
| `single_pillar_wv_seed42` | 0.66753 | 0.66880 | +0.00127 | 1/1/1 | 1 | 0 |
