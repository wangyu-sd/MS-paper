# DeepMet 与 2024–2026 顶刊质谱代谢组学实验设计深度调研报告

> **调研日期**：2026-12-18  
> **目标稿件**：**ORBIT-MS**（`/aaa/fionafyang/buddy1/whaleywang/MS-paper/main.tex`）  
> **对标标杆**：**DeepMet** (*Nature* 2026)、**DreaMS** (*Nature Biotechnology* 2025/2026)、**ICEBERG 1.0/2.0** (*Analytical Chemistry* 2024 / *Nature Methods* 2026)、**FIORA** (*Nature Communications* 2025)、**MassSpecGym** (*NeurIPS* 2024 / v1.5 2026) 及 **DiffMS / MADGEN / FOAM / MS-GPT** (2025–2026)

---

## Section 1：DeepMet 深度精读（为什么能发 *Nature* 正刊？）

### 1.1 文章定位与核心信息
* **论文标题**：*Language model-guided anticipation and discovery of mammalian metabolites*
* **期刊与年份**：***Nature***, Vol. 651, pp. 211–220 (2026)（预印本始于 2024）
* **核心团队**：Hantao Qiang、Fei Wang、Russell Greiner、David S. Wishart（University of Alberta）、Joshua D. Rabinowitz（Princeton University）、Michael A. Skinnider（Princeton / UBC）等。
* **核心定位**：直接向代谢组学最痛的“**暗物质（dark metabolome）**”开火——非靶向 LC-MS/MS 在生物样本中检测到数以万计的小分子峰，但绝大多数未知物在 HMDB/GNPS 等静态参考库中**根本不存在**。DeepMet 跳出了“在已知数据库里卷检索 Top-1”的红海，首次提出**“先用化学语言模型预言未知代谢物的存在，再用质谱去生物样本里验证并捕获它”**的范式反转。

### 1.2 核心方法（极简而高杠杆的三段式闭环）
1. **化学语言模型先验（DeepMet CLM）**：
   * 在已知哺乳动物内源性代谢物结构（主要源自 **HMDB** 等人工精校语料）的 **SMILES** 字符串上训练自回归化学语言模型；
   * 模型隐式学习代谢网络的**潜在生物合成语法（latent biosynthetic logic）**，无需手工编写酶促反应规则（区别于 BioTransformer / MINE），即可从头采样并生成数百万个高生物合理性的“未记录候选代谢物”（支撑 HMDB 姊妹假想库 *HypoMet*）。
2. **质谱正向模拟与同位素约束耦合**：
   * 将 DeepMet 生成的假想代谢物通过前向 $\text{MS/MS}$ 预测器（**CFM-ID** / **FraGNNet**）转化为虚拟二级谱图库；
   * 在真实非靶向 LC-MS/MS 数据中，结合**精确质量（exact mass）**、**前向预测 $\text{MS/MS}$ 谱图匹配**、**体内稳定同位素示踪（in vivo $^{13}\text{C}$ labeling** 及配套对比学习模型 *Isopleth*）以及**色谱保留时间（RT）**约束，高通量筛出高置信未知代谢物候选。
3. **前瞻性化学合成标准品验证**：
   * 对筛选出的高概率假想结构，定向进行**化学合成或商业化合物库采购（如 Mcule / Enamine）**，在真实生物样本上做 **MS/MS + RT 共流出匹配**，将其直接提升至 **MSI Level 1** 确证。

### 1.3 全部实验设计与验证队列
* **实验 1：留一/交叉验证模拟“未知物发现”（Held-Out HMDB Benchmark）**
  * **切分逻辑**：严格将已知 HMDB 代谢物从训练集中留出（held-out / cross-validation），测试模型能否“重新发明”这些从未见过的真实代谢物，并与传统规则扩增工具（如 BioTransformer / MINE）及 PubChem 随机基线对照。
  * **硬指标（仅凭精确质量）**：仅输入精确质量，DeepMet 的采样概率排序即可将留出的真实代谢物排进 **Top-3 约 51%**、**Top-10 约 72%**。
  * **硬指标（耦合 MS/MS 预测）**：将 DeepMet 生成池与 **CFM-ID** 前向模拟谱图耦合，在实验 $\text{MS/MS}$ 上对留出代谢物的精确结构赋值率达到 **52%（正离子模式）** 和 **49%（负离子模式）**。
* **实验 2：多层次消融与先验有效性验证**
  * 系统验证了化学语言模型先验概率、跨库防泄漏切分、同位素示踪层（$^{13}\text{C}$ 碳数/前体约束）以及 MS/MS 谱图打分对缩小候选空间、压低假阳性率的独立贡献。
* **实验 3：跨物种真实复杂生物队列前瞻发现（Prospective Discovery）**
  * **验证队列**：覆盖**小鼠多组织与体液**（如肝脏、血清、尿液等）及**人体生物样本**（血浆、尿液等）的非靶向 LC-MS/MS 数据。
  * **湿实验闭环**：通过定向合成与购置**真实化学标准品**，以 **MS/MS 镜像匹配 + RT 共流出** 完成 **MSI Level 1 确证**，成功发现并鉴定了**数十个（reported as several dozen / 36 个）结构多样、此前从未被 HMDB 收录的全新哺乳动物代谢物**（涵盖新型氨基酸结合物、酰基酰胺及中间代谢物等）。

### 1.4 深度拆解：DeepMet 为什么能发 *Nature* 正刊？
1. **问题定义升维**：不卷 MassSpecGym 256-way 检索小数点，而是直击代谢组学核心痛点——“数据库里根本没有的分子怎么找出来”。
2. **数据效率极高，方法克制**：DeepMet 本身并非百亿参数巨兽，而是用极其干净的“生物合成语法先验 × 现有 MS/MS 预测器 × 同位素示踪”组合拳，逻辑链条短而无懈可击。
3. **湿实验铁证直接封口**：数十个全新哺乳动物代谢物的 **合成标准品 MSI Level 1 确证**，让任何算法或分析化学审稿人都无法质疑“模型是不是在编造假结构”。
4. **生态落地清晰**：产出的假想代谢物库（如 *HypoMet*）直接反哺 HMDB 社区，具备长期引用价值。

---

## Section 2：5 篇顶刊标杆实验设计横向对照表（vs ORBIT-MS 最新进展）

> 注：ORBIT-MS 一列已同步截至 **2026-12-18** 的最新里程碑（含 **`ORBIT W+V-v13`** 历史性 SOTA、**D6 库外类似物检索**、**P2-5 Conformal Risk–Coverage 与 21,927 键 GFN2-xTB 定量验证**）。

| 对比维度 | **DeepMet**<br>(*Nature* 2026) | **DreaMS**<br>(*Nat. Biotechnol.* 2025/26) | **ICEBERG 1.0 / 2.0**<br>(*Anal. Chem.* 24 / *Nat. Meth.* 26) | **FIORA**<br>(*Nat. Commun.* 2025) | **MassSpecGym + DiffMS / MADGEN / FOAM / MS-GPT**<br>(NeurIPS 24 / ICML-ICLR 25–26) | **ORBIT-MS（本工作·最新状态）** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **核心任务与范式** | SMILES 化学语言模型预言未知代谢物 + CFM-ID/FraGNNet 匹配 | 自监督 Transformer 谱图基础模型（掩蔽峰 + RT 序预训练）+ Atlas | 两阶段物理断键 DAG 前向模拟器 + 谱熵损失 + 对比微调 | 局域键邻域 GNN 单步断键模拟 + 多模态 RT/CCS | 标准化无泄漏基准 + 离散图扩散 / 骨架生成 / 前向循环重排 / 后验查询 LM | 统一 **W-G-V-MMA** 物理世界模型（砌块对齐 + 神经符号生成 + 物理断键 + 反事实甄别）+ 自进化 |
| **数据集与切分协议** | HMDB 留出交叉验证（Held-out）；小鼠多组织 + 人血浆/尿液真实队列 | **GeMS**（700M 原始 / 24M 非冗余预训练）+ **201M DreaMS Atlas**；Murcko 骨架 / MCES 严格切分 | NIST'20 + MassSpecGym + MSnLib + **90M PubChem 预计算库**；随机切分 + 独立分子切分 | NIST + MassBank + GNPS + MSnLib + **CASMI 2016/2022**；InChIKey / 连通性互斥切分 | **MassSpecGym**（23.1 万谱图）；**MCES 拓扑距离 + Murcko 骨架**防泄漏切分（2026 v1.5 审计） | MassSpecGym（`n=2,522` 全集 / `2,114` 严格未见）+ **CASMI 2022 零重叠 (`n=134`)** + 13.4 万跨加合 + 7,552 万 GeMS 聚类；严格 8,674 禁用 IK14 零重叠 |
| **核心评价指标** | 精确质量 Top-3 (~51%) / Top-10 (~72%)；耦合 MS/MS 精确赋值 **52% Pos / 49% Neg** | 谱图相似性、类似物检索、分子网络纯度、元素（氟）检测 AUC/F1 | 余弦/谱熵相似度；NIST'20 **40.0% T1 / 92% T10**；MassSpecGym **48.30% T1 / 87.03% T10 / MRR 0.6223** | 中位余弦相似度；MassSpecGym **40.5% T1**；CASMI T1 检索；**RT/CCS 误差（CCS <10%）** | **Exact@1/10** + **Tanimoto** + **MCES 距离** + 化学有效性（区分有公式 vs 无公式） | **`W+V-v13` MassSpecGym 47.62% T1 / 81.01% T5 (#1) / 89.89% T10 (#1) / MRR 0.6229 (#1)**；**CASMI 2022 零重叠全指标 #1（26.87% T1 / 65.67% T10 / MRR 0.3892）**；无公式 de novo 15.86% Exact@1；Conformal 风险覆盖（200×） |
| **反捷径与消融控制** | 对比规则法（BioTransformer/MINE）与同位素/谱图模块消融 | 预训练任务（掩蔽峰 vs RT 序）消融；揭露无微调谱图相似性的局限 | **教科书级消融阶梯**：谱熵损失 + sqrt 峰强缩放 + PubChem/变异体对比微调（NIST'20 T1 `25.1% → 40.0%`） | GNN 层数（4–6 层）、局部邻域半径、H 重排状态与 CE 条件化消融 | *MassSpecGym in the Wild* 专项审计早期模型数据泄漏与先验捷径 | **领域最严反捷径体系**：`+0.05 Da` 峰漂移坍塌（**-94.0% / -96.9%**）、空谱坍塌、16,442 对同分子式互换谱因果检验（84.5%）、揭露 MIST 16.18% 泄漏；**尚需补齐 `wv82 → W-v13 → W+V-v13` 逐项消融阶梯** |
| **跨仪器 / 跨极性泛化** | 正/负离子双模式分别评估（52% vs 49%） | 跨多源 MassIVE/GNPS 仪器无监督预训练 | ICEBERG 2.0 显式支持多碰撞能量（CE）与正/负双极性（需对应极性训练） | 显式建模 CE、极性与仪器类型；在 CASMI 2016/2022 检验跨模式泛化 | 主要集中于 MassSpecGym（Orbitrap/Q-TOF 正离子为主） | **零样本跨极性 `[M−H]⁻`**（仅正离子训练，`n=30,542` 达 61.1–62.8% T1，互换 90.8%）；Orbitrap/Q-TOF 与 CID→EAD 零样本；**待补 CASMI 2026 timsTOF (`n=1,213`) 多模型横评** |
| **库外类似物 / 暗物质发现** | **核心强项**：直接生成库外全新代谢物，突破静态参考库上限 | **核心强项**：201M Atlas 分子网络 + 类似物检索 + 无同位素特征含氟物挖掘 | 依赖 90M PubChem 预计算库（仍受限于已知 PubChem 结构空间，无 de novo 能力） | 用于参考谱图库扩增，本身无 de novo 结构生成能力 | 专注 **de novo 暗化学空间生成**（DiffMS/MADGEN/MS-GPT）；FOAM 引入前向模拟重排 | **D6 库外类似物检索全指标 #1**（GT 移除，`n=2,522`，Top-5 Max Tan `0.3923`，Hit@0.70 `19.03%`）；MMA 砌块交集突破零异构体骨架盲区（65.5%）；1,116 条裂解规律 + 4,450 万库审计 |
| **湿实验或正交验证** | **极强**：定向合成/购置标准品，**MSI Level 1 确证 ~36 个全新哺乳动物代谢物** + $^{13}\text{C}$ 同位素示踪 | **极强**：发现全新植物含氟代谢物家族，完成 **NMR 与标准品湿实验确证** | 临床生物标志物与环境降解物真实样本案例 + 断键图物理可解释性 | 真实代谢物注释案例 + **RT / CCS 正交理化维度**验证 | 纯计算基准与方法论验证（无湿实验） | **超强计算正交验证**：21,927 键 **GFN2-xTB 量子键能**（`Δ=-6.67 kcal/mol`, `ρ=+0.2941, P=3.81e-186`）、108 个时间前瞻新增标准品、C18 RT 盲法相关（`ρ=0.720`）；**尚缺自有合成标准品 MSI Level 1 湿实验** |

---

## Section 3：ORBIT-MS 可立刻直接借鉴的 6 个顶刊级实验设计升级

按照执行周期与投入产出比，严格拆分为 **“纯计算·本周即可落地（5 项）”** 与 **“最小湿实验·冲 *Nature* 正刊决定性加分项（1 项）”**：

### 一、纯计算 · 本周即可落地的 5 项升级

#### 升级 1：借鉴 DeepMet —— 增加「Held-Out 未知代谢物预言基准（无库发现闭环）」
* **借鉴来源**：DeepMet (*Nature* 2026) 的核心说服力实验——留出已知 HMDB 代谢物，先测“仅凭精确质量 Top-3/Top-10 预言率”，再测“耦合 MS/MS 正/负离子后的精确赋值率（52% pos / 49% neg）”。
* **ORBIT-MS 落地做法**：
  * 利用 ORBIT-MS 已有的 **2025–2026 新增 108 个时间前瞻标准品**（以及严格留出的 HMDB/微生物代谢物子集），构建与 DeepMet 完全同构的 **“时间盲法未知代谢物发现评测”**：
  * 依次报告：① 仅凭 MMA 砌块先验 + 精确质量的生成覆盖率（Top-3 / Top-10）；② 叠加冻结物理引擎 **`W+V-v13`**（正离子与零样本负离子）后的精确结构赋值率；③ 重点突出 **DeepMet 无法覆盖的非哺乳动物/肠道菌群/植物暗化学空间**（DeepMet 强依赖哺乳动物 HMDB 语法，而 ORBIT-MS 基于气相裂解物理与通用酶促砌块，不受物种限制）。
* **审稿人收益**：直接将 ORBIT-MS 锚定到 *Nature* 级“未知代谢物发现”叙事，与 DeepMet 形成清晰互补与代际对话。

#### 升级 2：借鉴 ICEBERG 2.0 —— 补齐「`wv82 → W-v13 → W+V-v13` 逐项消融阶梯」+「CASMI 2026 timsTOF 跨代仪器横评」
* **借鉴来源**：ICEBERG 2.0 (*Nature Methods* 2026) 通过极清晰的消融阶梯（从 25.1% → 40.0%）证明每一项物理/对比设计的净贡献；FIORA (*Nat. Commun.* 2025) 通过 CASMI 检验跨条件零样本泛化。
* **ORBIT-MS 落地做法**：
  1. 在 MassSpecGym TEST (`n=2,522`) 上补一张干净的 **Ablation Ladder 表/图**：从基础 `RRKM wv82` (26.49% T1) → 加入 5-state H-shift 与物理容量升级 `W-v13` (35.33% T1) → 加入 16-way 同分子式硬负样本与反事实甄别 `W+V-v13` (**47.62% T1 / 89.89% T10 / MRR 0.6229**)，同步记录每一步的 `+0.05 Da` 反捷径坍塌幅度（证明涨点 100% 来自真实物理峰而非结构先验作弊）；
  2. 利用磁盘已有数据 `batch1_casmi2026_and_af1`（**1,213 条 CASMI 2026 timsTOF 谱图**），同台跑 `ORBIT W+V-v13` vs `ICEBERG 2.1` vs `FIORA*` vs `MIST*`，给出跨代全新质谱硬件的零样本迁移证据。
* **审稿人收益**：把 `W+V-v13` 历史性超越 `ICEBERG 2.1` 的战果，从“单一结果”升格为“可解释、可归因、跨硬件稳健”的顶刊铁证。

#### 升级 3：借鉴 MassSpecGym / DiffMS / MS-GPT / FOAM —— 补齐「同口径 De Novo 三联指标（Exact@k + Tanimoto + MCES）与循环一致性重排」
* **借鉴来源**：MassSpecGym (v1.5) 与 DiffMS / MADGEN / MS-GPT 已将 **MCES 拓扑距离** 确立为 de novo 生成的行业必报指标；FOAM 证明了“生成器 + 前向模拟器循环一致性重排”的巨大威力。
* **ORBIT-MS 落地做法**：
  1. 在 MassSpecGym TEST 与 CASMI 2022 (`n=154/134`) 上，统一计算并汇报 **Exact@1/10、Morgan Tanimoto、MCES 距离**三联指标，与 DiffMS / MADGEN / MS-GPT / CFM-ID 4.0 同口径对齐（彻底消除旧版 Fig. 2a “输入与候选池不一致”的审稿雷区）；
  2. 增加一组 **FOAM 式循环一致性对照**：展示 ORBIT 生成器 $G$ 产出的 de novo 候选，经自家 `W+V-v13`（及对比接入 `ICEBERG 2.1`）前向重排后的 Exact@1 与 MCES 净增益，直观展示 **“生成 Reach × 物理 Conversion”闭环不可替代性**。

#### 升级 4：借鉴 FIORA & DeepMet —— 构建「MS/MS + C18 RT + Conformal 风险门控」多模态级联实战
* **借鉴来源**：FIORA (*Nat. Commun.* 2025) 联合预测 MS/MS + RT + CCS；DeepMet 用 RT + 同位素约束把真实生物样本假阳性压到极低。
* **ORBIT-MS 落地做法**：
  * 将 ORBIT-MS 已完成的 **C18 RT 盲法预测（$\rho=0.720$）** 与 **P2-5 Split-Conformal Risk Control** 串联到 `W+V-v13` 上，在 CASMI 2022 或真实生物样本子集上展示**三步级联增益曲线**：
    `纯 MS/MS (W+V-v13)` → `+ C18 RT 窗口过滤` → `+ Conformal 风险控制（如保证错误率 ≤ 10% / 20% 时的精确覆盖率）`。
  * 这直接回应了分析化学审稿人关于“真实临床非靶向代谢组学没有 256 候选池，怎么控制假发现率”的核心追问。

#### 升级 5：借鉴 DreaMS Atlas & ICEBERG PubChem Atlas —— 交付「社区即用型公共资产包」
* **借鉴来源**：*Nature Biotechnology* 与 *Nature Methods* 极度看重社区基础设施价值（DreaMS 201M Atlas、ICEBERG 90M PubChem 库、FIORA `pip` 包）。
* **ORBIT-MS 落地做法**（1–2 天工程打包）：
  1. 发布 **ORBIT-Audit Blacklist v1.0**（1,453 个高置信公共库错标谱图清单及纠错结构，含 GNPS/MassBank/ReDU ID，供社区直接过滤）；
  2. 发布 **ORBIT-FragLaws DB v1.0**（1,116 条自主发现的气相裂解规律机器可读表，附 SMARTS 模板、质量漂移与复现统计）；
  3. 封装轻量化 `orbit-ms` Python CLI（支持输入 `.mgf` / `.mzML` 一键输出 Top-k 结构、Conformal 置信区间与断键归属图），并在论文 *Code & Data Availability* 明确给出。

---

### 二、最小湿实验加分项（2–4 周冲刺 *Nature* / *Nature Biotechnology* 正刊的决定性闭环）

#### 升级 6：借鉴 DeepMet 的「最小可行性合成标准品 MSI Level 1 闭环」+ 极简功能验证
* **为什么必须考虑**：在 *Nature* / *Nature Biotechnology* 审稿生态中，DeepMet（~36 个合成标准品）、DreaMS（含氟新代谢物 NMR/标准品）、COSMIC（2 个合成胆汁酸标准品）、Reverse Metabolomics（胆汁酸合成库 + 受体功能）共同确立了一个隐性门槛——**只要正文宣称发现了新生物代谢物（尤其是 ORBIT-MS 正文中的母胎跨胎盘微生物暗代谢物与 Lead 1/2/3 受体配体），至少要有 2–5 个真实标准品的 MSI Level 1 确证**。
* **最小可行性方案（低成本、高杠杆、2–4 周可闭环）**：
  1. **精选 3–5 个旗舰 PubChem-absent 暗代谢物**：优先挑选正文已标注“**一步酰胺/酯缩合即可从廉价商业砌块合成**”或可从 Enamine/Mcule 直接定制的 3–5 个母胎/菌群候选分子（涵盖 Lead 1–GPR119、Lead 2–FXR、Lead 3–AhR）；
  2. **MSI Level 1 双重铁证**：在对应人血浆/粪便/菌群提取物中注入合成标准品（spiking），展示 **① 色谱共流出（$|\Delta\mathrm{RT}| < 0.1\ \text{min}$）** 与 **② 镜像 $\text{MS/MS}$ 谱图（cosine $> 0.85$）**；
  3. **可选超强加分（+2 周外包）**：若目标是 *Nature* 正刊，对已确证的 1–3 个旗舰分子外包一套标准化 **FXR / AhR / GPR119 细胞报告基因（Luciferase $\text{EC}_{50}$ 剂量曲线）**，同时将文中计算辅助的 OpenMM MD 从 `20 ns` 升级为 `100 ns × 3` 独立重复。
* **战略取舍建议**：
  * 若**立即投稿 *Nature Methods* / *Nature Machine Intelligence***：完成 **升级 1–5（纯计算，1 周内）** 即可具备极强竞争力（双榜超越 `ICEBERG 2.1` + 量子键能第一性原理 + 最严反捷径审计 + 4,450 万库纠错），同时适当收敛正文对“母胎受体激活”的生物学强宣称，将其定位为“可检验假说”；
  * 若**志在冲击 *Nature* 正刊 / *Nature Biotechnology***：在升级 1–5 基础上补齐 **升级 6（3–5 个一步合成标准品 MSI Level 1 共流出 + 1 组报告基因 $\text{EC}_{50}$）**，即可彻底抹平与 DeepMet / DreaMS 的最后一道护城河。
