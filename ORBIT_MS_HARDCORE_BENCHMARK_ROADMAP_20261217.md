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

---

## 二、正在运行中的高价值实验（In-Progress）

| 编号 | 实验内容 | 算力 / 节点 | 预计完成 | 落盘路径 |
|---|---|---|---|---|
| **R1** | **Cycle 07 统一 W-G-V-MMA 断点续训（Epoch 2–3）**<br>`orbit_paper_leakfree_c07_8h20_20261217_0733` | 太极 `8×H20`（实测提速 **8.3×**） | 2026-12-17 ~18:00 | `evo-os-main/outputs/evo_os_v3_paper_leakfree_live/taiji_cycles/C6-Shared-v2-Cycle07/` |
| **✅ R2（已完成）** | **ORBIT 零训练双引擎融合（`RRKM wv82 + Contrastive W-v12`，`n = 2,522`）**<br>无权 RRF：`29.42% T1 / 59.32% T5 / 72.72% T10 / MRR 0.4313`（纯 CE 无 MMA 达 **`29.86% T1 / 59.67% T5 / MRR 0.4334`**, Med `3.0`）；OOD (`<0.5`, `n=2,095`) **`29.31%` vs `MIST*` `19.81%` (+9.50 pp, `p=5.6e-31`)** | 本机 T4/CPU | **已完成** | `orbit-ms/outputs/paper_fullscale_20261215/batch2_full_test_256way/orbit_ensemble_wv82_wv12_full_2522_summary.json` |
| **R3** | **独立外部湿实验 CASMI 2022（`n = 154`）多模型同台横评**<br>（ORBIT wv82 / W-v12 / 融合、FIORA v1.0.0*、ICEBERG 2.1、MIST*、MIST-FP*、JESTR 2025、SpecLib 5-NN） | 本机 T4/CPU | 进行中（ORBIT 融合已出：`16.2% T1 / 38.3% T5 / MRR 0.268`） | `orbit-ms/outputs/paper_fullscale_20261215/batch4_casmi2022_head_to_head/` |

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

### P0-2：ORBIT-W 同口径难负样本对比微调（`ORBIT-Contrastive-Physics`）+ 物理鲁棒性对照
- **对应图表**：**Fig. 3a, b, d** & **Extended Data Table**
- **审稿人痛点**：“为什么纯物理 ORBIT（26.5%）低于监督正向解谱 ICEBERG 2.1（48.3%）和 FIORA（40.5%）？”
- **具体执行**：
  1. 在严格 `paper_leakfree` MassSpecGym 161K TRAIN 上，给 ORBIT-W 物理主干加上与 ICEBERG 同口径的 **in-formula 难负样本对比损失（+ CE 插补消融）**，量化“差距来自训练目标 vs 来自物理表征”；
  2. 同台对比 `ORBIT-Contrastive-Physics` vs `ICEBERG 2.1` vs `FIORA v1.0.0*` 在 4 个物理压力场景下的表现：
     - `+0.05 Da` 质荷比平移反捷径（ICEBERG 暴跌至 `0.71%`）；
     - 零样本跨极性 `[M−H]⁻`（`n = 30,542`）与多加合物（`[M+Na]+`, `[M+K]+`, `[M+Cl]-`）；
     - 严格低相似度 OOD（`MaxTan < 0.30` / `< 0.40`）；
     - 25%–50% 嵌合共隔离（Chimeric）与 20%–40% 峰缺失（Dropout）。
- **预计耗时**：太极 `8×H20` 仅需 ~20–30 分钟（待 Cycle 07 释放 H20 后执行）。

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
