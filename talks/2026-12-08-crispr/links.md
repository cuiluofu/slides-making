# 超链接素材

## 主讲论文
- 论文（开放获取）：https://doi.org/10.1038/s41564-026-02480-7
- 投稿 2025-12-22，接收 2026-08-11，在线发表 2026-10-29
- Nature Microbiology 11: 3253–3267 (2026)
- 通讯作者：Simon Roux, Emiley A. Eloe-Fadrosh（DOE 联合基因组研究所 JGI）

## 可点开的资源（被追问时现场打开，很有说服力）
- Spacer 数据库主页（含 notebooks 和下载）：https://spacers.jgi.doe.gov
- SpacerExtractor 源码：https://code.jgi.doe.gov/SRoux/spacerextractor
- bioconda 安装包：https://bioconda.github.io/recipes/spacerextractor/README.html
- 分析与绘图脚本：https://github.com/simroux/globalspacers_scripts
- 补充数据（Figshare）：https://doi.org/10.6084/m9.figshare.33089930
- 原始数据（NERSC）：https://portal.nersc.gov/dna/microbial/prokpubs/spacer_database_resources/
- JGI 科普稿（图好、适合做封面）：https://jgi.doe.gov/user-science/science-stories/mapping-microbes-arms-race-viruses-planetary-scale

## 脉络论文（每篇一句话 + 链接）
| 年份 | 论文 | 一句话 | 链接 |
|---|---|---|---|
| 1990 | Altschul et al., BLAST, J Mol Biol 215:403 | 第一次能回答"这个相似是不是碰巧"——E-value | https://doi.org/10.1016/S0022-2836(05)80360-2 |
| 2007 | Barrangou et al., Science 315:1709（Roux ref 14） | 证实 CRISPR 是针对病毒的获得性免疫 | https://doi.org/10.1126/science.1138140 |
| 2008 | Andersson & Banfield, Science 320:1047（ref 22） | 首次在自然群落里读 CRISPR 记录；只有最近获得的 spacer 匹配共存病毒 | https://doi.org/10.1126/science.1157358 |
| 2013 | Skennerton, Imelfort & Tyson, Crass, NAR 41:e105（ref 35） | CRISPR 阵列难组装，于是直接从未组装的 reads 里识别 | https://doi.org/10.1093/nar/gkt183 |
| 2016 | Callahan et al., DADA2, Nat Methods 13:581（ref 75） | 用误差模型做去噪，不聚成 OTU；Roux 借它给 spacer 去噪 | https://doi.org/10.1038/nmeth.3869 |
| 2016 | Páez-Espino et al., Nature 536:425（ref 54） | 用 spacer 把病毒连到宿主，规模化的第一步 | https://doi.org/10.1038/nature19094 |
| 2023 | Hwang, Roux et al., Nat Microbiol 8:946（ref 38） | 观察到跨远缘分类域的病毒—宿主关联，本文的伏笔 | https://doi.org/10.1038/s41564-023-01347-5 |
| 2025 | Neri, Roux et al., Bioinformatics 42:btag394（ref 48） | 工具选择会显著改变 spacer–protospacer 检测结果 | https://doi.org/10.1093/bioinformatics/btag394 |
| 2024 | Zhang et al., Cell Genom 5:100725（ref 21） | 结论相反：人肠道中 spacer 获取是罕见事件。本文认为是方法差异所致 | https://doi.org/10.1016/j.xgen.2024.100725 |

## 论文内部的"经典零件"（彩蛋页用）
| 工具 | 来源 | 在本文里做什么 |
|---|---|---|
| Bowtie（ref 77, 2009） | BWT / FM-index 家族 | 把 4 亿条 spacer 比对到病毒和质粒库 |
| BLAST+ dustmasker（ref 80） | BLAST 工具箱 | 屏蔽低复杂度区域，去掉假命中 |
| HMMER（ref 83） | профиль HMM | 检测 DGR 逆转录酶、anti-CRISPR 基因 |
| DADA2 误差模型（ref 75） | 16S 扩增子去噪 | 给 repeat 和 spacer 去噪 |
| CD-HIT（ref 69） | 序列聚类 | repeat 与 spacer 去冗余 |
| CRT → minced → CRISPRCasTyper（ref 68, 40） | CRISPR 识别工具链 | 预测 repeat 和 CRISPR 类型 |

## 可能被问到的问题
1. 长读长普及后这个方法会不会过时？——会，而且作者自己在讨论里就这么说。但数据库和 DGR 这个发现不会。
2. 为什么不用三代？——存量数据是二代的。选长读长，样本数就会从 46.7 万掉到 1（对比 Brady 组 2026 年那篇单样本 2.5 Tbp 土壤论文）。
3. 怎么排除假阳性？——三层：去噪 + 过滤、反转序列阴性对照（0.03%）、≥10 次近似精确命中的闸门；另有 PAM 预测作为独立佐证。
4. 阈值 10 是怎么来的？——不是选的，是验证的：≥10 组与已知宿主的一致性从 45.9% 升到 76.8%。
5. 结论有多强？——作者自己说只反映"基因组进入细胞"这一步，不等于成功感染。

## 备用弹药（不上幻灯片，被追问才说）
- **去噪怎么做的**：借用 DADA2 为 16S 扩增子设计的误差模型，用泊松分布判断一条低覆盖的 repeat/spacer 是否源于测序错误（假定错误率 0.001）
- **还过滤了什么**：低复杂度、读段边缘、长度离群、末端异常保守的 spacer 全部剔除；一个 repeat 在一个样本里不足 5 条 spacer 就整体丢弃
- **另一重独立验证**：在命中位点周围能为 68.2% 的 repeat 预测出 PAM，且与文献已知 motif 吻合。随机噪声旁边不会复现出生物学 motif
- **singleton 的处理**：67.0% 的 spacer 只在一条读段上出现过；降低聚类阈值后发现其中 62.9% 与同组其他 spacer 都不相似，更可能是真正罕见的 spacer 而非假象
- **方法学验证**：他们还用模拟数据做了基准测试——从 200 个已知基因组模拟读段，在三种覆盖度和两种错误率下，与 Crass、MetaCRAST 比较 recall / FDR / F1
- **匹配的覆盖面**：36.1% 的病毒序列有命中，高质量有尾噬菌体达 81.8%，质粒 59.9%；相比现有数据库，病毒和质粒的宿主连接分别增加 6 倍和 2 倍
- **规模的其他数字**：repeat 库 581,889 条（来自 383,318 个基因组 + 33,727 个宏基因组）；去冗余后 409,584,943 条 spacer；18,168,404 个 spacer set；1642 万个 virus–repeat 配对
