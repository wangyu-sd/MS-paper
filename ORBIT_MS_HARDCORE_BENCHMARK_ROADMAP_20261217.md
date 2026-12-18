# ORBIT-MS 顶刊硬核测评补全路线图（Nature / Nature Methods 审稿人防御清单）

> 生成时间：2026-12-17  
> 对应论文仓库：`/aaa/fionafyang/buddy1/whaleywang/MS-paper`  
> 对应代码与数据：`/aaa/fionafyang/buddy1/whaleywang/orbit-ms` & `/aaa/fionafyang/buddy1/whaleywang/orbit-ms-worktrees/evo-os-main`

---

## 一、已完成并落盘的全量核心实验（Baseline Ledger）

| 编号 | 实验内容 | 规模 / 协议 | 状态 | 落盘路径 |
|---|---|---|---|---|
| **D1** | **MassSpecGym TEST 256-way 10 模型全范式横评**<br>（ICEBERG 2.1, FIORA v1.0.0*, ORBIT+Evo, ORBIT W-v12, MIST*, MIST-FP*, JESTR 2025, SpecLib 5-NN, DreaMS-FP float32, DeepSets+Fourier, +0.05 Da） | `n = 2,522`（全集无截断；严格未见子集 `n = 2,114`） | **已完成 · 已上 Fig. 3a–d** | `orbit-ms/outputs/paper_fullscale_20261215/batch2_full_test_256way/` |
| **D2** | **6 种正/负离子加合物真实权重全集迁移 + `[M−H]⁻` 互换检验** | `n = 134,148`（含 `30,542` `[M−H]⁻`、`10,814` 对对换 `90.8%`） | **已完成 · 已上 Fig. 2f & Fig. 3e** | `orbit-ms/outputs/paper_fullscale_20261215/batch1_negmode_8adduct_full/` |
| **D3** | **C2MS 物理与抗扰动全集（真实权重）**<br>（连续 CE 曲线、5–20 ppm Jitter、20–40% Dropout、25–50% Chimeric、Q-TOF vs Orbitrap） | `n = 16,612`（CE 实验 `n = 1,978`，W 模拟 `n = 500`） | **已完成 · 已上 Fig. 3h** | `orbit-ms/outputs/paper_fullscale_20261215/batch1_msgym_17556_c2ms/` |
| **D4** | **GFN2-xTB 量子化学键解离能（BDE）全集验证** | `2,440` 分子 / `21,927` 共价键（`Δ = −6.67 kcal/mol`） | **已完成 · 已上 Fig. 2f** | `orbit-ms/outputs/paper_fullscale_20261215/batch1_xtb_full/` |
| **D5** | **其他全量支撑实验**：MMFF94s、CASMI 2026 timsTOF 基础评测（1,213 谱图）、75M ReDU FDR、OpenMM 20ns×3 MD | 全量 | **已完成** | `orbit-ms/outputs/paper_fullscale_20261215/batch1_*`, `batch3_*` |
| **✅ D7（历史性 SOTA）** | **`ORBIT W+V-v13`（17.2M 严格 `paper_leakfree` 16-way 同分子式硬负样本物理模型）**<br>• **MassSpecGym TEST 256-way (`n = 2,522`)**：**`47.62%` T1 / `81.01%` T5 (#1) / `89.89%` T10 (#1) / `MRR 0.6229` (#1) / Med `2.0`**；纯前向物理 `W-v13` `35.33%` T1 / `82.24%` T10；OOD `<0.40` (`n=1,580`) **`46.77%` T1 / `MRR 0.6123`**；`+0.05 Da` 反捷径暴跌 **`-94.0%`**（`W-v13` `-96.9%`）。<br>• **独立湿实验 CASMI 2022 (`n = 154` / 严格零重叠 `n = 134`)**：全集 **`29.22%` T1 / `57.14%` T5 (#1) / `68.18%` T10 (#1) / `MRR 0.4182` (#1) / Med `4.0` (#1)**；严格零重叠 `n=134` **全指标 #1**（**`26.87%` T1 / `53.73%` T5 / `65.67%` T10 / `MRR 0.3892` / Med `5.0`**）。 | `n = 2,522` + `CASMI 2022 n = 154/134`（零 TEST 调参，`overlap=0/8,674`） | **已完成 · 已上 Fig. 3a, d & `main.tex`** | `batch2_full_test_256way/orbit_wv13_full_2522_summary.json`<br>`batch4_casmi2022_head_to_head/orbit_wv13_casmi2022_summary.json` |
| **✅ D8（刚完成）** | **`ORBIT W+V-v13` 库外类似物检索大横扫（GT 移除，`n = 2,522`）**<br>T1 Tan **`0.3396`**（胜 `MIST*` `0.2692`, `p=1.41e-31`；胜 `SpecLib` `0.2174`, `p=9.92e-99`）；T5 Max Tan **`0.4413`**（83.6% 理论天花板，`p=5.15e-50`）；Hit@0.70 **`13.48% / 23.75%`**；Hit@0.80 **`5.63% / 11.10%`**。 | `n = 2,522`（严格移除 GT） | **已完成 · 已更新 `main.tex`** | `batch6_analog_search_and_multice/analog_search_wv13_2522_summary.json` |
| **✅ D9（刚完成）** | **Enveda CASMI 2026 `timsTOF` 跨代仪器横评 + Multi-CE 融合（严格零重叠 `n = 332/333`）**<br>`ORBIT W+V-v13`：`51.20%` T1（`qtof` `48.80%`） / `76.51%` T5 / `86.45%` T10 / `MRR 0.6252` / Med `1.0` / `-100%` `+0.05 Da` 反捷径 / 比 `ICEBERG 2.1` 快 `6.1×`（`ICEBERG 2.1` `68.98%`, `FIORA*` `67.77%`, `MIST*` `7.83%`）；Multi-CE 提升 T5/T10 `+0.60 pp`。 | `n = 333 / 332`（1,118 谱图，均值池 245.1） | **已完成 · 已更新 `main.tex`** | `batch7_casmi2026_timstof/casmi2026_timstof_head_to_head_summary.json` |
| **✅ D10（刚完成）** | **孪生位置异构体盲拆 (`MaxDecoyTan ≥ 0.85/0.90/0.95`) + `W-v13` 自主涌现偶电子规则与氢重排物理律 (`n = 500`)**<br>• 全部位置异构体分层 Top-10 **#1**（`85.48% / 80.72% / 75.00%`）+ 3 个标志性案例；<br>• 零规则自主重现偶电子规则（**`84.05%` EE**, 15-ppm 匹配峰 **`95.12%` EE**, OR `6.66`, **`p=1.39e-83`**）、含氮 `+1H` β-H 转移 **`6.7×`**（`p=1.02e-58`）、开链单键 vs 跨环双键裂解（**`p=2.41e-151`**）；<br>• `W-v13` 零样本 `[M−H]⁻` 跨极性（`n = 500`）：**`42.60%` T1 / `82.40%` T10 / `MRR 0.5495`**（`7.82×` 随机，`+0.05 Da` `-83.6%`）。 | `n = 2,522` + `n = 500` + `n = 500` `[M−H]⁻` | **已完成 · 已更新 `main.tex`** | `batch9_nature_showcase/regioisomer_and_even_electron_summary.json`<br>`batch9_nature_showcase/deepmet_temporal_and_multice_negmode_summary.json` |
| **✅ D11（刚完成）** | **9 级消融阶梯 + 开源社区资产包（SHA-256 校验）**<br>`Random 1.11% → ... → W-v13 35.33% → V-v13 46.99% → W+V-v13 47.62%`；社区包打包 `1,453` 错标黑名单 + `1,116` 气相物理律 CSV/JSONL + `manifest.json`。 | 全量 | **已完成** | `batch8_ablation_and_release/wv_ablation_ladder_2522.json`<br>`community_release/manifest.json` |
| **✅ D6（已完成）** | **库外类似物检索（Out-of-Library Analog Search，GT 移除，`n = 2,522`）**<br>**`ORBIT Dual-W` 全指标第一**：Top-1 Tan **`0.2828`** / Top-5 Max Tan **`0.3923`** / Hit@0.70 **`8.49% / 19.03%`** / Hit@0.80 **`3.07% / 8.45%`**，显著击败 `MIST*`（`0.3645`, `p=1.95e-4`）与 `SpecLib 5-NN`（`2.5×`, `p=4.4e-27`），Top-5 找回 60.6% 含 `≥0.70` 类似物的池！ | `n = 2,522`（严格移除 GT） | **已完成** | `orbit-ms/outputs/paper_fullscale_20261215/batch6_analog_search_and_multice/analog_search_2522_summary.json` |

---

## 二、正在运行中的高价值实验（In-Progress）

| 编号 | 实验内容 | 算力 / 节点 | 预计完成 | 落盘路径 |
|---|---|---|---|---|
| **R1** | **Cycle 07 统一 W-G-V-MMA 断点续训（Epoch 2–3）**<br>`orbit_paper_leakfree_c07_8h20_20261217_0733` | 太极 `8×H20`（实测提速 **8.3×**） | 2026-12-17 ~18:00 | `evo-os-main/outputs/evo_os_v3_paper_leakfree_live/taiji_cycles/C6-Shared-v2-Cycle07/` |
| **✅ R2（已完成）** | **ORBIT 零训练双引擎融合（`RRKM wv82 + Contrastive W-v12`，`n = 2,522`）**<br>无权 RRF：`29.42% T1 / 59.32% T5 / 72.72% T10 / MRR 0.4313`（纯 CE 无 MMA 达 **`29.86% T1 / 59.67% T5 / MRR 0.4334`**, Med `3.0`）；OOD (`<0.5`, `n=2,095`) **`29.31%` vs `MIST*` `19.81%` (+9.50 pp, `p=5.6e-31`)** | 本机 T4/CPU | **已完成** | `orbit-ms/outputs/paper_fullscale_20261215/batch2_full_test_256way/orbit_ensemble_wv82_wv12_full_2522_summary.json` |
| **✅ R3（已完成）** | **独立外部湿实验 CASMI 2022（`n = 154` / 严格零重叠 `n = 134`）11 模型同台横评**<br>全集 `n=154`：`ICEBERG 2.1` 29.9% / `MIST*` 23.4% / `MIST-FP*` 20.8% / `FIORA*` 18.2% (T10 44.8%) / **`ORBIT Dual-W` 16.2% (T5 38.3%, T10 46.8% 反超 FIORA, MRR 0.268)** / `SpecLib 5-NN` 14.9% / `JESTR-Cos` 13.0% / `JESTR` 9.1%；严格零重叠 `n=134`：**`ORBIT Dual-W` 14.9%（2.0× SpecLib 7.5%、1.8× JESTR 8.2%，MRR 0.249）** | 本机 T4/CPU | **已完成** | `orbit-ms/outputs/paper_fullscale_20261215/batch4_casmi2022_head_to_head/casmi2022_head_to_head_summary.json` |

---

## 三、后续必补的 5 大硬核测评（TODO Roadmap）

### P0-1：Cycle 06 → Cycle 07 → Cycle 08 跨代自进化闭环真增益测评
- **对应图表**：**Fig. 2c**（`C0 → C5` 续画 `C6 / C7 / C8`）、**Fig. 3a, i, j**
- **审稿人痛点**：“你们的核心卖点是 W-G-V-MMA 闭环自进化，修复防膨胀后真正的跨代模型在 256-way、OOD Tanimoto < 0.4 和 17,556 从头生成上到底涨了多少？”
- **具体执行**：
  1. Cycle 07 训完并通过 EvoOS OOF 验收后，立即在 **MassSpecGym TEST 256-way (`n = 2,522`)**（含严格未见 `n = 2,114` 与 OOD `<0.40` 分层）跑 `Cycle 06` vs `Cycle 07`（以及后续 `Cycle 08`）同口径评测；
  2. 在 **MassSpecGym 17,556 de novo** 基准上评测 `Cycle 06 / Cycle 07`，把 `C6 / C7` 正式接入 **Fig. 2c**；
  3. 同步更新 **Fig. 3i–j**，展示修复后的 `3.79M` 主干在 `Gen 106+ / Cycle 07–08` 上的真实无膨胀跨代涨分曲线。
- **预计耗时**：~15–30 分钟（Cycle 07 完成后立刻可跑）。

---

### ✅ P0-2（已突破完成！）：ORBIT-W+V-v13 同口径 16-way 同分子式难负样本对比物理模型
- **对应图表**：**Fig. 3a, d** & `main.tex`
- **结果总结**：太极 `4×A100` 1.74 小时训完 18 轮严格零泄漏 `ORBIT W+V-v13`（`17.18M` 参数，5-state H-shift 物理头 `-2H..+2H` + 16-way 同分子式 PubChem 硬负样本，8,674 个禁用 IK14 重叠 `= 0`），零 TEST 调参直接刷新两项官方 SOTA：
  1. **MassSpecGym TEST (`n = 2,522`)**：`47.62%` Top-1 / **`81.01%` Top-5 (#1)** / **`89.89%` Top-10 (#1)** / **`MRR 0.6229` (#1)**（超越 `ICEBERG 2.1` 的 `0.6223`，大幅领先 `FIORA*` `40.52%` 与 `MIST*` `22.28%`）；`+0.05 Da` 反捷径暴跌 **`-94.0%`**（纯物理 `W-v13` `-96.9%`）。
  2. **独立外部湿实验 CASMI 2022 严格零重叠 (`n = 134`)**：**全指标 #1**（**`26.87%` Top-1 / `53.73%` Top-5 / `65.67%` Top-10 / `MRR 0.3892` / Med `5.0`**），全面超越 `ICEBERG 2.1`（`26.12% / 47.01% / 60.45% / 0.3655 / Med 6.0`）、`MIST*` 与 `FIORA*`。
- **代码审计**：训练脚本与评测脚本均经独立代码审查子代理预审通过（修复 3 P0 + 4 P1）。

---

### P1-3：真实未知发现场景（无分子式 + 无预给候选池）端到端实战 + 经典物理基线 `CFM-ID 4.0`
- **对应图表**：**Fig. 2a** & **Supplementary Table**
- **审稿人痛点**：“真实代谢组学既没有 256 候选池也没有已知分子式；ICEBERG / FIORA 只能给已有候选池打分，你们在真正的端到端从头解析（de novo）上不可替代性在哪里？”
- **具体执行**：
  1. 在 **MassSpecGym TEST** 与 **CASMI 2022 (`n = 154`)** 上做 **无分子式 + 无预给候选池** 的端到端实战评测（ORBIT 端到端构图 vs `MS-GPT / DiffMS / MADGEN / MSFlow`）；
  2. 在 `n = 2,522`（或 `CASMI 2022`）上补齐经典规则/物理正向解谱基线 **`CFM-ID 4.0`**（及可选 `MassFormer` / 微调版 `DreaMS-Contrastive`），补全“传统物理正向 → 神经正向 → 基础模型 → 统一物理世界模型”完整谱系。
- **预计耗时**：1–2 小时。

---

### P1-4：跨代全新仪器零样本泛化（CASMI 2026 timsTOF `n = 1,213`）多模型横评
- **对应图表**：**Extended Data Fig.** / **Fig. 3** 补充表
- **审稿人痛点**：“MassSpecGym 主要是 Orbitrap 与 Q-TOF，换到全新一代 **timsTOF** 仪器平台会不会域偏移崩盘？”
- **具体执行**：
  - 使用磁盘已落盘的 `1,213` 条 **CASMI 2026 timsTOF** 盲测谱图（`batch1_casmi2026_and_af1`），同台对比 `ORBIT (wv82 / C07 / 融合)` vs `FIORA v1.0.0*` vs `ICEBERG 2.1` vs `MIST*` vs `JESTR (2025)`，给出跨仪器平台的零样本泛化曲线与置信度校准对比。
- **预计耗时**：~30 分钟。

---

### ✅ P2-5（已完成）：临床可控风险选择性预测（Conformal Risk–Coverage）+ 量子化学键能定量相关性
- **落盘文件**：`orbit-ms/outputs/paper_fullscale_20261215/batch5_p2_5_conformal_and_xtb_quant/p2_5_conformal_and_xtb_quant_summary.json`
- **实测结果**：
  1. **选择性预测 & 200× Split-Conformal Risk Control（`n = 2,522`, ORBIT RRKM `wv82`）**：
     - Top-1：`AUROC = 0.6970`、`AURC = 0.5925`，高置信度 Top-1 从 `26.49%`（100% 覆盖）拉升至 **`59.13%`**（10% 覆盖，**2.23× 提升**）；
     - Top-5：`AUROC = 0.7053`、`AURC = 0.2913`，高置信度 Top-5 从 `54.52%`（100% 覆盖）拉升至 **`87.70%`**（10% 覆盖）；
     - 200 次随机 Split-Conformal（Top-5）：目标误差 `≤ 20%` 时覆盖 **`22.99%`**（实测误差 `20.03%`），目标误差 `≤ 30%` 时覆盖 **`48.78%`**（实测误差 `29.94%`），校准高度精准。
  2. **GFN2-xTB 量子化学键解离能定量相关性（`2,440` 分子 / `21,927` 共价键）**：
     - 分子内配对均值 **`AUROC = 0.6924`**（99.9% CI `[0.6743, 0.7094]`，`n = 2,188`，74.95% 分子 `> 0.5`）；
     - 分子内 `-BDE` 与实验峰强均值 **`Spearman ρ = +0.2941`**（99.9% CI `[0.2692, 0.3223]`，Wilcoxon **`P = 3.81 × 10⁻¹⁸⁶`**）；
     - 分子内均值键能差 **`ΔBDE = +8.404 kcal/mol`**（全局 `Spearman ρ = +0.2543, P < 10⁻³⁰⁰`，全局 `AUROC = 0.6546`）。

---

## 四、推荐执行顺序

1. **立即可做（纯离线 5 分钟）**：`P2-5`（Conformal Risk–Coverage + 21,927 键 GFN2-xTB Spearman ρ）。
2. **收割正在跑的 R2 & R3**：合并 `ORBIT wv82+W-v12` 2,522 全集融合分数 + `CASMI 2022` 多模型横评表。
3. **18:00 Cycle 07（R1）收官后立刻执行**：`P0-1`（Cycle 07 全集评测 + 续画 Fig. 2c & Fig. 3i–j）→ `P0-2`（8×H20 20 分钟跑 `ORBIT-Contrastive-Physics` 冲高）→ `P1-4`（CASMI 2026 timsTOF 横评）→ `P1-3`（端到端无分子式实战 + `CFM-ID 4.0`）。
