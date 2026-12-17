# ORBIT-MS 对标 2022–2026 Nature/Science 系质谱解析顶刊前沿差距分析与定刊冲刺路线图

> **调研基准日期**：2026-12-17  
> **对标稿件**：`/aaa/fionafyang/buddy1/whaleywang/MS-paper/main.tex`（*De novo elucidation of the dark metabolome with ORBIT-MS*）  
> **调研范围**：2021–2026 年 *Nature*、*Nature Biotechnology*、*Nature Methods*、*Nature Machine Intelligence*、*Nature Communications* 及 NeurIPS/ICML 质谱解析与计算代谢组学顶刊标杆工作。

---

## 一、2022–2026 Nature 系质谱解析顶刊全景对比表

| 模型 / 工作 | 期刊与年份 | 核心范式 | 数据集规模 | 核心算法硬指标 | 最打动审稿人的湿实验 / 生物学发现 | 开源 / 工具生态化 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DeepMet** (Qiang, Rabinowitz, Wishart, Skinnider 等) | ***Nature*** (2026.01) | 化学语言模型（SMILES）学习代谢物生物合成语法，提前“预测存在”再与 MS/MS + CFM-ID 耦合匹配 | 人类与小鼠多组织/体液非靶向代谢组 + 已知代谢物语料 | 专注未知代谢物生成先验与命中率（非 MassSpecGym 刷榜导向） | **合成/购置真实化学标准品，MSI Level 1 确证发现 36 个全新哺乳动物代谢物**（跨越人血浆与小鼠组织） | 开源模型与预测代谢物库 |
| **Reverse Metabolomics** (Gentry, Dorrestein 等) | ***Nature*** (2024) | “反向代谢组学”：先组合化学合成新代谢物库测 MS/MS，再在公开库（GNPS/MASST）中反向挖掘表型关联 | 数千个公开人体/临床 MS/MS 数据集（MassIVE/GNPS） | 谱图匹配直连临床队列（4 个独立人体队列验证） | **大规模化学合成新胆汁酸结合物库**；发现与克罗恩病（IBD）强关联；**纯菌培养 + $\text{CD4}^+$ T 细胞 IFN-$\gamma$ + PXR 受体功能湿实验闭环** | 深度集成 GNPS / MASST / ReDU 公共生态 |
| **DreaMS** (Bushuiev, Pluskal 等) | ***Nature Biotechnology*** (2025/2026) | 自监督 Transformer 质谱基础模型（掩蔽峰预测 + 色谱保留序预测）+ 谱图表征微调 | **GeMS 700M 原始谱图**（24M 非冗余预训练）+ **201M 谱图 DreaMS Atlas** | 谱图相似性检索、分子网络构建、属性/元素预测 SOTA（但无微调直接做 256-way 同分子式检索仅 6.9% Top-1） | 攻克氟元素无同位素特征的质谱痛点，**发现并定向湿实验表征了一类全新植物含氟代谢物（至少 9 个新结构）** | 极强：开源权重、HuggingFace/PyPI 包、**2.01 亿谱图 DreaMS Atlas** |
| **COSMIC** (Hoffmann, Böcker, Dorrestein 等) | ***Nature Biotechnology*** (2022) | 置信度打分框架（核密度 $p$ 值 + SVM），与 SIRIUS/CSI:FingerID 耦合实现无参考谱库 FDR 控制 | 公开参考库 + 大规模生物样本 | 显著区分真/假数据库命中，控制全库 FDR | 发现 **12 个全新天然胆汁酸结构**，其中 9 个专家裂解确证、**2 个通过化学合成标准品 MSI Level 1 确证** | 深度集成 **SIRIUS 5/6** 桌面端与 CLI（数万用户） |
| **CANOPUS** (Dührkop, Böcker 等) | ***Nature Biotechnology*** (2021) | 深度神经网络直接从 $\text{MS}^2$ 预测 2,497 个 ClassyFire 化学分类本体（无需任何结构库） | GNPS/NIST + 数百万分子指纹训练 | 高精度预测未知物化学家族 | 在无结构库命中的植物/肠道样本中揭示全新化学类别分布变化 | 深度集成 **SIRIUS 5/6** |
| **ICEBERG 2.0 / 2.1** (Wang, Goldman, Coley 等) | ***Nature Methods*** (2026.12; 2024–2025 预印本) | 两阶段几何深度学习前向裂解 DAG 模拟器（`ICEBERG-Generate` 断键图 + `ICEBERG-Score` Transformer 强弱与氢重排）+ 对比微调 | NIST'20 + MassSpecGym + **9,000 万 PubChem 预计算谱图库** | **MassSpecGym 256-way 检索 48.30% Top-1 / 87.03% Top-10（MRR 0.6223）**；NIST'20 ~40–42% Top-1 / ~92% Top-10 | 构建 90M PubChem 虚拟谱图图谱，直接把昂贵的湿实验标准品验证缩小到 Top 候选 | 开源代码、预训练权重、大规模 PubChem 模拟谱图库 |
| **MSNovelist** (Stravs, Dührkop, Böcker, Zamboni) | ***Nature Methods*** (2022) | 指纹预测（CSI:FingerID）+ LSTM 编码-解码器，从 $\text{MS}^2$ 端到端 de novo 生成 SMILES | GNPS + 百万级指纹-结构对 | 开创性 de novo 生成（早期非分子严格切分下 Top-1 ~25%，但在严格分子独立切分下显著下滑） | 示范对参考库缺失的生物/环境未知物进行无库从头结构推断 | 集成入 **SIRIUS 5/6** |
| **MIST / MIST-CF** (Goldman, Coley 等) | ***Nature Machine Intelligence*** (2023) | 化学式 Transformer（显式编码峰化学式与成对中性丢失），预测分子指纹与对比嵌入 | CANOPUS / GNPS / NIST | 速度快于传统裂解树；MassSpecGym 256-way Contrastive 22.28% Top-1（剔除 16.2% 泄漏后 14.38%） | 展示跨数据集代谢物注释与对比检索的实用性（偏计算方法论） | 开源 GitHub + 成为领域默认强基线 |
| **FIORA** (Nowatzky 等) | ***Nature Communications*** (2025.03) | 局域化学键邻域 GNN，预测单步断键概率、氢丢失及 **RT / CCS**，显式建模碰撞能量（CE）与极性 | MSnLib / MassBank / NIST 等多库 | GPU 极速前向模拟；**MassSpecGym 256-way 检索 40.5% Top-1**；模拟余弦相似度超越 CFM-ID 与早期 ICEBERG | 支持多模态（MS/MS + RT + CCS）联合扩增参考谱图库，CASMI 实战验证 | 极佳：轻量开源 PyPI 包 + GPU 极速推理 |
| **MS2Query** / **MS2DeepScore 2.0** (de Jonge, Huber, van der Hooft 等) | ***Nature Communications*** (2023 / 2026) | MS2Query 融合 Spec2Vec + MS2DeepScore + 随机森林搜相似物；MS2DeepScore 2.0 实现**跨正负离子模式**结构相似性预测 | GNPS / MassBank 全量参考库 | 大幅提升精确匹配与结构类似物（analogue）检索精度；打通正负模式互搜 + 不确定性质量评估 | 实现跨正负离子模式分子网络整合，直接服务日常非靶向代谢组注释 | 极佳：PyPI 包，无缝接入 `matchms` / GNPS |
| **MassSpecGym** / **DiffMS** / **MADGEN** / **JESTR** / **GEMS** | NeurIPS 2024 / ICML 2025 / OpenReview 2025–2026 | 标准化无泄漏评测基准（MassSpecGym）+ 离散图扩散（DiffMS）、骨架检索生成（MADGEN）、联合嵌入（JESTR）、指纹引导图编辑搜索（GEMS） | MassSpecGym（23.1 万谱图，MCES 严格切分） | DiffMS 公式条件 de novo **2.30% Top-1**（NPLIB1 8.34%）；JESTR 256-way 检索 **11.70% Top-1**；GEMS/MS-GPT 刷新公式条件编辑上限 | 偏 ML 算法与基准规范（2026 *MassSpecGym in the Wild* 揭露了早期基线泄漏问题） | HuggingFace 数据集 + 标准化 Python 评测套件 |
| **ORBIT-MS（本工作）** | **待投（目标 Nature 系）** | 统一 **W-G-V-MMA** 物理世界模型（酶促砌块对齐 + 神经符号阶梯生成 + 谱图盲断键世界模型 + 反事实异构体甄别）+ **Wake-Sleep-Hindsight & EvoOS** 双层闭环自进化 | MassSpecGym + CASMI + 7,552 万 GeMS 聚类 + 4,450 万谱图库审计 + 13.4 万跨加合分子 | **无公式 de novo 15.86% Exact@1**（有公式 42.74%）；256-way 检索 **26.49% Top-1**（严格未见 27.58%）；零样本负离子 61.1–62.8% Top-1；发现 1,116 条裂解规律（$r=0.906$） | **全计算+公开库验证**：108 个 2025–2026 新增标准品时间前瞻确证、21,927 键 GFN2-xTB 量子验证、4,450 万谱图库审计（1,453 错标污染 76.6% 研究）、母胎传递与 20 ns MD 受体假说（**尚无自有化学合成与受体湿实验**） | 开源 GitHub 代码与权重（尚缺一站式 CLI/Web/预计算图谱生态） |

---

## 二、ORBIT-MS 与 *Nature* 正刊 / *Nature Biotechnology* / *Nature Methods* 的 6 大真实差距

以下直指核心短板，不吹不黑，全部基于 `main.tex` 的真实数据与顶刊审稿人的实际拒稿逻辑：

### 差距 1：核心算法硬指标存在“可见天花板”，尤其在固定池检索与大分子区域被新 SOTA 压制
1. **256-way 检索显著落后于 ICEBERG 2.1 和 FIORA**：在官方 MassSpecGym 256-way 检索（$n=2,522$）中，ORBIT-MS 为 **26.49% Top-1（MRR 0.3975）**，而 Fig. 3a 同台展示的 **ICEBERG 2.1 (`msg_all`) 高达 48.30%（MRR 0.6223）**，**FIORA v1.0 也达到 40.5%**。审稿人必然追问：*“既然你们主打物理世界模型 $W$，为什么你们的 $W$ 在前向模拟（10 ppm Hungarian cosine 仅 0.085–0.089）和同分子式排序上大幅落后于同样基于断键图的前向模型 ICEBERG 2.1 和 FIORA？”*
2. **$>500\ \text{Da}$ 复杂代谢物出现性能断崖**：文中坦承在 $>500\ \text{Da}$ 的重分子/多官能团共轭物（$n=555$）上，ORBIT-MS 反被 MIST 压制（$\Delta\mathrm{MRR}=-0.101, p=9.1\times 10^{-5}$），在大环内酯与复杂稠环上受限于 3-cut 与 140-state RRKM DAG 视野。而真实天然产物和人体关键脂质/糖苷恰恰大量分布在 $500\text{–}900\ \text{Da}$。
3. **105 代 EvoOS 自进化的外部泛化增益未达统计显著**：这是 `main.tex` 中极易被 ML 审稿人“一击毙命”的软肋——EvoOS 在内部验证集上仅用 **$n=24$ 个分子/代** 驱动 105 代进化（适应度 $0.223 \to 0.260$），但在官方 2,522 分子固定池评测上，EvoMMA 相比冻结基础 $W(\mathrm{CE})$ 的 MRR 仅为 `0.3975 vs 0.3963`（**$p=0.55$，统计完全不显著**）。如果“105 代自主进化”在官方大测试集上几乎没有显著涨点，审稿人会质疑其是否只是对 24 个验证分子的过拟合或边际噪音。
4. **De novo 对比基线口径尚未完全拉齐**：Fig. 2a 图注明确写到 `Reference methods differ in inputs and candidate pools`。在 2026 年 *MassSpecGym in the Wild* 严查公平评测的环境下，若不把公式条件 de novo（42.74%）与 **DiffMS / MADGEN / MS-GPT / GEMS** 放在**完全一致的测试集子集、输入特征与无泄漏口径**下正面对比，很难过 *Nature Methods* / *Nature Machine Intelligence* 的技术审稿关。

### 差距 2：缺乏“自有湿实验闭环”（化学合成标准品 + 真实受体功能验证）——冲 *Nature* / *Nature Biotech* 的最大硬伤
* 对比近期顶刊门槛：**DeepMet (*Nature* 2026)** 合成/验证了 36 个全新哺乳动物代谢物；**Reverse Metabolomics (*Nature* 2024)** 合成了新胆汁酸库并做了 T 细胞/PXR 湿实验；**DreaMS (*Nature Biotech* 2025)** 湿实验表征了 9 个新含氟植物代谢物；**COSMIC (*Nature Biotech* 2022)** 合成标准品 Level 1 确证了 2 个全新胆汁酸。
* 反观 ORBIT-MS：**全文零自有湿实验**。尽管我们设计了非常聪明的“2025–2026 公开库新增标准品时间前瞻验证（108 个 Level 1）”和 C18 RT 盲法相关（$\rho=0.720$），但对于正文大书特书的**母胎跨胎盘微生物暗代谢物与 3 个旗舰受体配体（Lead 1–GPR119、Lead 2–FXR、Lead 3–AhR）**：
  1. 没有哪怕 **1 个 PubChem-absent NCE** 通过化学合成标准品在真实人体/菌群样本中完成 **LC-MS/MS 共流出（co-elution）+ MS/MS 镜像谱图 MSI Level 1 确证**；
  2. 20.0 ns 的单次显式水 MD 在结构生物学审稿人眼中过短（顶刊惯例通常要求 $\ge 100\text{–}500\ \text{ns}$ 且 3 次独立重复），且无法替代 **体外受体报告基因实验（如 FXR/AhR/GPR119 的荧光素酶 $\text{EC}_{50}$ 剂量曲线）**。尤其正文自己强调“55% 的 NCE 可通过一步酰胺/酯缩合从商业砌块合成”，审稿人一定会反问：*“既然一步就能合成，为什么不花两周合成 3–5 个做标准品共流出和受体激活实验？”*

### 差距 3：端到端“无分子式、全加合离子”真实临床实战仍有明显短板
* 真实非靶向 LC-MS/MS 样本中，用户并不知道分子式，且存在大量非质子化加合离子、MS1 同位素峰信息、多级 $\text{MS}^n$ 和嵌合共洗脱谱图。
* 目前 ORBIT-MS 在 $[\mathrm{M}+\mathrm{Na}]^+$（29.2%）、$[\mathrm{M}-\mathrm{H}_2\mathrm{O}+\mathrm{H}]^+$（19.8%）、$[\mathrm{M}+\mathrm{K}]^+$（7.7%）和 $[\mathrm{M}+\mathrm{Cl}]^-$（6.1%）上准确率断崖式下跌；且正文尚未展示将 ORBIT-MS 与 **SIRIUS/MIST-CF（MS1+MS2 分子式推断）** 组成真正“原始 `.mzML` $\to$ 结构”的端到端实战流水线评测。

### 差距 4：模型参数容量偏小与社区工具生态化差距
* **容量与上限权衡**：ORBIT-MS 的 $W$ 仅 221K 参数、$V$ 仅 306K 参数、$G$ 仅 4.49M 参数。轻量化带来了 348–388 spectra/s 的高速优势，但也解释了为何在 30% 重排峰与 $>500\ \text{Da}$ 复杂结构上拟合能力不如更大容量的 ICEBERG 2.1 或基础模型。
* **工具化生态欠缺**：*Nature Methods* 和 *Nature Biotechnology* 极度看重“论文发表次日，全世界的代谢组学家能否直接用上”。SIRIUS 6 有桌面端/CLI，DreaMS 有 2.01 亿谱图 Atlas 和 PyPI，FIORA/MS2DeepScore 2.0 有 `pip install` 与 `matchms` 原生插件。ORBIT-MS 目前仍以研究型 GitHub 仓库为主，缺乏一键安装 CLI、GNPS/MZmine 插件、在线 Web 查询界面或可供检索的“1,453 错标库黑名单 / 1,116 裂解规律数据库”公共门户。

### 差距 5：叙事“贪多嚼不烂”（Kitchen-Sink Syndrome），导致审稿人攻击面成倍放大
* 当前 `main.tex` 同时塞进了 **5–6 篇独立大文章的体量**：① W-G-V-MMA 物理 de novo 框架；② 105 代 EvoOS 自进化；③ 肠道菌群两级进化 + 母胎跨胎盘传递 + FXR/AhR/GPR119 受体 MD；④ 1,116 条气相裂解规律自主发现；⑤ 4,450 万谱图公共库法医审计（1,453 错标）；⑥ 21,927 键 GFN2-xTB 量子验证 + 脑脊液 BBB 渗透。
* *Nature* 系编辑的核心审美是 **“单核爆破、逻辑闭环”**。把 6 个跨领域故事硬塞进一篇稿件，会导致编辑同时邀请 **AI 算法、分析化学/质谱物理、肠道微生物组、计算药理/MD、公共数据库维护** 5 类审稿人——只要其中任何 1 类审稿人抓住自己领域的短板（如 MD 太短无湿实验、EvoOS 外推不显著、检索输给 ICEBERG），就会直接给出致命拒稿意见。

### 差距 6：图表过载与文内多处统计口径不一致（“审稿人地雷”）
* **视觉过载**：Fig. 3 单图包含 `a–j` 共 10 个高密度复合子图（含 10 模型双视图、2D 等高线、7 臂雨云脊线、多曲线等），加上 10 张同样极度密集的 Extended Data Figs，远超 *Nature* 系“每张主图 4–6 面板、核心结论 5 秒可读”的排版标准。
* **文内数字与口径打架（必须在投稿前逐一清零）**：
  1. 负离子零样本测试集口径混用：正文与 Fig. 3e 写 `30,542` 标准品（61.1% / 61.9%），Fig. 2f 图注写 `n=22,000`，Fig. 5b 又写 `11,000-spectrum external cohort`（62.84%）；
  2. 吞吐量数字不一致：Results 第 2 节写 `388.1 spectra/s`，第 3 节写 `348 spectra/s`；
  3. 10-ppm Hungarian cosine 不一致：第 2 节写 `0.0847 vs 0.0854`，第 3 节写 `0.0889 vs 0.0843`；
  4. 跨加合分子总数不一致：正文写 `134,103 molecules`，第 2 节和 Fig. 3e 写 `134,148 molecules`；
  5. MD 时长混用：Fig. 3j 为 `20.0 ns`，但 Extended Data Fig. 3f 仍保留 `100 ps` 弛豫图。

---

## 三、ORBIT-MS 独有的 4 大差异化优势（其他顶刊都没有的王牌）

如果能砍掉冗余、补齐短板，ORBIT-MS 拥有 4 张其他 2022–2026 顶刊（DreaMS、ICEBERG、FIORA、DeepMet、SIRIUS）**均不具备**的杀手锏：

1. **首个闭环耦合“生成 Reach”与“异构体甄别 Conversion”的统一物理世界模型（W-G-V-MMA）**
   * 现有顶刊全部割裂：DreaMS 只做表征检索，ICEBERG/FIORA 只做前向模拟排序（离不开静态结构库），DiffMS/MADGEN 只做黑盒生成且缺少物理反事实校验。
   * ORBIT-MS 首次利用生物碎片 Zipf 幂律（Top 1% 砌块覆盖 85.8% 峰），用 **MMA 多峰交集**突破新骨架天花板（零同分子式异构体测试集上骨架覆盖率 65.5% vs 整分子检索 0.0%），用**神经符号阶梯生成 $G$** 严格守恒元素/价态，再解耦**谱图盲世界模型 $W$** 与**反事实对比甄别器 $V (H_1/H_2)$** 破解同分子式异构体简并，最终在**完全无分子式条件下的 MassSpecGym 达到 15.86% Exact@1**（对比谱图检索 3.37%），且与 MIST 互补融合将成对甄别 AUROC 推升至 **0.936**。
2. **零样本跨极性 $[\mathrm{M}-\mathrm{H}]^-$ 迁移 + 21,927 键 GFN2-xTB 量子化学第一性原理对齐**
   * 绝大多数深度学习质谱模型（包括 ICEBERG、DiffMS、MIST）高度绑定正离子模式或依赖对应模式监督训练。ORBIT-MS 仅用正离子训练的冻结 $W$，交换负离子电荷保留先验即可在 **30,542 个严格未见 $[\mathrm{M}-\mathrm{H}]^-$ 标准品上零样本达到 61.1–62.8% Exact@1（MRR 0.72–0.73）**。
   * 更具震撼力的是 **零神经网络权重 GFN2-xTB 半经验量子化学验证**（2,440 个未见分子、21,927 根共价键）：实测断裂键比完整键平均弱 **$6.671\ \text{kcal/mol}$**（$p=9.29\times 10^{-278}$，分子内胜率 78.06%），而纯经典力场空间位阻对照（MMFF94s steric-only）完全失效（$p=1.0$）——直接将模型权重锚定在电子级共价键热力学第一性原理上。
3. **全领域最严苛的“反捷径因果验证范式”（Anti-Shortcut Causal Falsification）**
   * 在 *MassSpecGym in the Wild* (2026) 揭露多个高分模型存在数据泄漏和先验捷径的敏感期，ORBIT-MS 构建了教科书级的反作弊检验体系：
     * $+0.05\ \text{Da}$ 峰漂移坍塌测试（26.5% $\to$ 0.67%）与空谱坍塌测试（0.56%）；
     * **16,442 对未见湿实验同分子式互换谱图因果检验**（84.5% 胜率；负离子 10,814 对 90.8% 胜率）；
     * 盲法反事实删峰检验 + 跨仪器（Orbitrap vs Q-TOF）/ 跨激活模式（CID $\to$ EAD 零样本 $+1.88\ \text{pp}$）；
     * 首次定量揭露 **MIST 的 CANOPUS 训练集与 MassSpecGym 测试集存在 16.18%（408/2,522）精确 2D 结构泄漏**，在严格未见子集（$n=2,114$）上 ORBIT-MS 实现近两倍领先（27.58% vs 14.38%）。
4. **“物理残差 $\to$ 科学定律”与“4,450 万谱图公共库法医审计”的独特科学外延**
   * **自主发现物理有机化学规律**：从 72,626 分子的 $W$ 残差峰中无人工模板自主挖掘出 **1,116 条可复现气相裂解规律**（$r=0.906$，中位误差 0.12 mDa），并给出领域级物理洞见——**中性丢失算子具备跨未知 Murcko 骨架迁移能力（$+5.93\ \text{pp}$），而固定 $m/z$ 碎片为 $+0.00\ \text{pp}$**。
   * **公共库法医审计（极高社区影响力）**：利用冻结前向物理模型审计 10 大公共库 254 万参考谱图与 4,195 万生物谱图（总计 **4,450 万谱图**），揪出 **1,453 个高置信宪法异构体错标**（含对乙酰氨基酚、DMSO、$N$-乙酰血清素等常见标准品），并证实其像“错误放大器”一样污染了 **76.6%（314/410）的公开 MassIVE 研究**。这一发现本身就具备极高的 *Nature* / *Nature Biotechnology* 编辑传播价值。

---

## 四、精准定刊与冲刺路线图

根据三大目标期刊的真实审稿标准，给出分档定位与按**“1 周内纯计算可补”** vs **“1 个月湿实验可补”**分类的“敲门砖”清单：

### 档位 A：冲刺 *Nature* / *Science* 正刊（核心门槛：颠覆性科学发现 + 铁证如山的湿实验确证）
* **当前匹配度**：方法论创新与 4,450 万谱图库审计已达标，但**缺湿实验实锤**且**叙事过于分散**。若以纯计算版本直投 *Nature*，送审概率约 30–40%，一审被要求补合成标准品与受体实验的概率接近 100%。
* **叙事重构建议**：主线聚焦 **“物理学驱动的暗代谢组从头解析：从气相裂解定律、公共库纠错到母胎微生物新活性分子的发现”**（把 105 代 EvoOS 降级为方法支撑模块，不与核心生物/化学发现抢戏）。
* **必须补齐的敲门砖**：
  * **【1 周内可补（计算/文稿）】**
    1. **彻底清零文内数字口径冲突**（统一 30,542 vs 22,000 vs 11,000 负离子集、388 vs 348 spectra/s、134,148 vs 134,103、0.0847 vs 0.0889 等）。
    2. **升级 MD 模拟标准**：将 Lead 1/2/3 与同分子式 Decoy 的 OpenMM MD 从 `20 ns × 1` 延长至 **`100 ns × 3` 独立重复**，删除 Extended Data Fig. 3f 中过时的 `100 ps` 图。
    3. **正面解释“检索为何输给 ICEBERG 2.1/FIORA”**：把 $W$ 定位为“轻量化、零样本跨极性、可微/可审计的物理引擎”，并做一次 **ORBIT-MS ($G$) + ICEBERG 2.1/FIORA 重排** 的组合实验，证明 ORBIT-MS 的核心壁垒是 **无库 de novo Reach（把未知物造出来）+ 反事实物理校验**，而不是与纯检索模型拼单模块排序。
    4. **压缩主图面板**：每张主图精简到 4–6 个高可读面板，释放视觉呼吸感。
  * **【1 个月湿实验可补（冲正刊生死线）】**
    1. **化学合成/定制 5–8 个“一步可合成”的 PubChem-absent 核心 NCE（必须包含 Lead 1/2/3 与母胎传递代表分子）**：在原始生物样本或商业人血清/粪便/纯菌提取物中跑 **LC-MS/MS 共流出（RT 误差 $<0.1\ \text{min}$）+ MS/MS 镜像谱图匹配（cosine $>0.90$）**，拿到 **3–5 个无可辩驳的 MSI Level 1 新分子发现**（直接对标 *Nature* 2026 DeepMet 与 *Nature Biotech* 2022 COSMIC）。
    2. **补做 1–2 个体外受体功能湿实验**：用合成的 Lead 2 做 **FXR 荧光素酶报告基因 $\text{EC}_{50}$ 曲线**（与同分子式 PubChem Decoy 同板对照），或 Lead 3 做 **AhR 激活实验**。哪怕只有 **1 个新分子在真实细胞中走出显著优于同分子式 Decoy 的剂量效应曲线**，整篇论文就从“计算假说”跃升为 *Nature* 级化学-生物学闭环发现！

### 档位 B：冲刺 *Nature Biotechnology* / *Nature Methods*（**最推荐的高胜率主攻目标**）
* **当前匹配度**：**极高（75–85% 契合度）**。
  * 若投 ***Nature Methods***：主打 **“统一物理世界模型 W-G-V-MMA + 无公式 de novo 15.86% Exact@1 + 21,927 键量子化学对齐 + 4,450 万谱图库法医审计”**（极度契合 *Nature Methods* 对 ICEBERG、MSNovelist 的审美）。
  * 若投 ***Nature Biotechnology***：主打 **“物理驱动暗代谢组解析 + 1,116 气相裂解规律 + 4,450 万谱图库审计 + 母胎暗代谢物与 108 个 2025–2026 前瞻标准品确证”**（契合 DreaMS、COSMIC 的定位）。
* **必须补齐的敲门砖**：
  * **【1 周内可补（关键必做）】**
    1. **拉齐公式条件 de novo 公平对比表**：在完全一致的 MassSpecGym 官方测试切分上，把 ORBIT-MS 与 **DiffMS、MADGEN、MS-GPT、GEMS、MSNovelist** 做严格同口径对照（包含 Exact@1/10、MCES、Tanimoto 与运行时间），消除 Fig. 2a “输入与候选池不对齐”的硬伤。
    2. **补齐 EvoOS 自进化的大样本外推证明或果断瘦身**：要么用大样本 held-out 集（如 $n \ge 500$）证明 105 代 EvoOS 显著提升 **de novo Reach / Exact@1**（给出明确 $p<0.01$），要么在主文中大幅弱化 105 代 EvoOS 篇幅，聚焦经过严格检验的 Cycle 0–8 Wake-Sleep-Hindsight 协同进化（已有极强显著增益）。
    3. **端到端无分子式实战管线展示**：补充“原始谱图 $\to$ 分子式预测（MIST-CF/SIRIUS 或内置模块）$\to$ ORBIT-MS $G+W+V$”全自动端到端评测曲线，并给出运行耗时与显存占用对比。
    4. **工具化与社区交付物包装**：发布 `pip install orbit-ms` CLI、`HuggingFace` 权重、以及**“1,453 公共库错标审计清单 + 1,116 气相裂解规律表”**作为开放社区资源（极度讨好 *Nature Methods* / *Nature Biotech* 审稿人）。
    5. **统一全篇数字口径 + 精简主图面板**（同档位 A）。
  * **【1 个月湿实验可补（锦上添花/确保一次接收）】**
    * 购买或一步合成 **2–3 个代表性错标审计条目 + 2–3 个母胎/肠道新 NCE 标准品**，完成 LC-MS/MS 实测验证；同时弱化未经湿实验证实的受体药理声明（将 MD 作为 Supplementary 假说，避免药理审稿人发难）。

### 档位 C：保底冲刺 *Nature Machine Intelligence*（纯计算/AI for Science 顶刊）
* **当前匹配度**：**直接具备送审与高概率接收实力（>85%）**，完全不需要等待湿实验！
* **叙事聚焦**：聚焦 **“面向病态逆问题的物理世界模型与反事实闭环自进化（W-G-V-MMA）”**，强调：
  1. 物理分解（Reach vs Conversion、$W$ 与 $V$ 解耦、反事实 $H_1/H_2$）；
  2. 反捷径因果检验范式（$+0.05\ \text{Da}$、16,442 对互换谱、零样本跨极性、21,927 键 GFN2-xTB）；
  3. 神经残差符号化（自主发现 1,116 条气相规律 + 跨 Murcko 骨架泛化机理）。
* **必须补齐的敲门砖（全部 1 周内纯计算完成）**：
  1. 拉齐 MassSpecGym 上与 **DiffMS / MADGEN / MS-GPT / GEMS / ICEBERG 2.1 / FIORA** 的统一公平基准表与消融表（并展示 ORBIT-$G$ + ICEBERG/FIORA 融合上限）；
  2. 解决 EvoOS $n=24$ 内部验证集过小和 $p=0.55$ 问题（补足 $n\ge 500$ 的 de novo Reach 显著性检验）；
  3. 删减过重的生物学/药理学 MD 篇幅（保留母胎与 4,450 万库审计作为高影响力 Real-world Deployment Case Studies），全篇收紧为严密、克制、无懈可击的 AI for Science 方法论大作；
  4. 清零全部文内数字口径冲突与图表拥挤问题。

---

## 五、总结建议

1. **如果不做湿实验（1 周冲刺）**：建议优先冲 ***Nature Methods***（把 4,450 万谱图库审计 + 工具化 + 同口径 de novo 对比打磨到极致，主动收缩未经湿实验证实的受体药理声明）或 ***Nature Machine Intelligence***（胜率最高，1 周内即可清零所有硬伤）。
2. **如果愿意投入 3–4 周补最小闭环湿实验**：一步合成 **3–5 个核心 PubChem-absent NCE（含 Lead 2–FXR）** 做 LC-MS/MS 共流出确证 + **1 个 FXR/AhR 细胞荧光素酶 $\text{EC}_{50}$ 对照实验**，即可直接对标 DeepMet (*Nature* 2026) 与 DreaMS (*Nature Biotech* 2025)，具备正面冲刺 ***Nature*** 正刊或 ***Nature Biotechnology*** 的完整杀伤力。
