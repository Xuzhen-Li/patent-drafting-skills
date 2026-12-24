# patent-drafting-skills：零基础图解指南

[English](README.md)

本指南按步骤说明本仓 12 个技能如何把一个技术想法变成发明专利草稿。内容依据仓库 README、[docs/DESIGN.md](../../docs/DESIGN.md)、[shared/gates.md](../../shared/gates.md) 和各技能的 `SKILL.md`。套件支持三种模式：中国发明专利（`CN`）、美国发明专利非临时申请（`US`）和 PCT 国际申请（`PCT`）。

> 本页图片都是**教学示意图**，由 [`scripts/`](scripts/) 中的脚本根据仓库文档绘制。它们不是真实专利文件、不是真实检索结果，也不是审查决定。许可与校验值见 [FIGURE_ATTRIBUTION_20261224.md](../../FIGURE_ATTRIBUTION_20261224.md)。

本套件只提供撰写辅助，不是法律意见。提交前应由注册专利代理师或专利律师审阅。套件不会替你提交申请。

## 1. 全局流程

![12 个技能与 5 道人工关口](fig01_suite_overview_and_gates.png)

*图 1　12 个技能的顺序，以及 5 道人工关口。*

- 从 `patent-orchestrator`（技能 0）开始。它读取 `patent.yaml` 和 `LOG.md`，报告进度，并指向第一个未完成的阶段。
- 技能 1–5 把想法推进到锁定的发明点；技能 6–11 把锁定的发明点写成申请文件。
- 每个阶段结束后回到总控。
- **人工关口**会让流程停下，直到发明人明确确认。沉默或“看起来可以”不算确认。

| 关口 | 名称 | 在哪个技能之后关闭 | 建议用语 |
|---|---|---|---|
| G1 | 发明锁定 invention lock | `invention-disclosure-intake` | 发明人确认锁定交底 |
| G2 | 检索结果确认 prior-art review | `prior-art-search` | 发明人确认检索结果 |
| G3 | 发明点锁定 inventive-point lock | `inventive-point-finder` | 发明人确认发明点 |
| G4 | 权利要求锁定 claim-set lock | `claims-drafter` | 发明人确认权利要求 |
| G5 | 最终文本包 final package | `patent-docx-export` | 发明人确认文本包 |

## 2. 建立项目（技能 1）

`patent-project-setup` 创建 `patent.yaml`、`LOG.md`、`00-disclosure/` 到 `09-package/` 各目录，以及空白交底书模板。如果已有旧稿，它会把旧稿以只读方式复制到 `incoming/`，并在 `intake_score.json` 中评估最早的真实缺口。初始化不会锁定发明。

## 3. 从交底到发明点（技能 2–5）

![从交底到发明点](fig02_disclosure_search_inventive_points.png)

*图 2　交底访谈、客体筛查、现有技术检索和发明点梳理，以及关口 G1–G3。*

1. **`invention-disclosure-intake`**：分三轮访谈，写出 `00-disclosure/disclosure.md`。`fact_ledger.md` 中每个特征都有来源标签（`user-confirmed`、`copied-from-file`、`summarized`、`suggested`、`open`），每个效果都有效果证据等级（`measured`、`experienced`、`directly-inferable`、`unverified`）。缺失事实保留【待发明人确认】。之后是 G1。
2. **`patentability-screen`**：筛查保护客体和实用性。CN 看专利法第 2、5、25 条；US 看 35 U.S.C. § 101。CN 模式可建议发明专利、实用新型、两者或都不建议。它可能让流程停止。
3. **`prior-art-search`**：在官方数据库中做真实检索，保留带公开号和链接的文献，用 `yes`、`partial`、`no`、`unknown` 填写 `feature_matrix.csv`。没读过的格子写 `unknown`，不能写 `no`。之后是 G2。
4. **`inventive-point-finder`**：选定一项最接近的现有技术，列出区别技术特征，按 CN 三步法、US § 103 或 PCT 第 33 条分析。它给发明点排序，安排退守位置，并记录 `unity_decision`（`one-invention`、`documented-combination` 或 `split-pending`）。`split-pending` 不能锁定。之后是 G3。

## 4. 权利要求、说明书和摘要（技能 6–8）

![权利要求、说明书和摘要](fig03_claims_description_abstract.png)

*图 3　先画引用关系再写权利要求；说明书及其审查文件；摘要限长；法域对照表。*

- **`claims-drafter`**：先写 `04-claims/dependency_sketch.md`，你回复看过引用关系后才写权利要求句子。CN 独立权利要求默认用“其特征在于”的两段式；US 权利要求优先用 `comprising`。从属权利要求按退守位置形成阶梯。`check_antecedent.py` 检查引用基础（先“一种”，后“所述”）。`fee_note.md` 只提示超额权利要求费，不设权利要求数量上限。之后是 G4。
- **`description-writer`**：按法域的章节顺序写 `05-description/description.md`，同时写出 `support_matrix.md`、`admission_review.md`、`domain_review.md` 和 `added_matter.md`。
- **`abstract-writer`**：写 `06-abstract/abstract.md`。CN 摘要不超过 300 字，US/PCT 不超过 150 个单词，由 `check_abstract.py` 检查。

## 5. 附图与一致性检查（技能 9–10）

![附图与一致性检查](fig04_drawings_and_consistency.png)

*图 4　冻结部件母版、可编辑源、带校验值的附图，以及一致性报告中的五项检查。*

- **`patent-drawings`**：先冻结 `07-drawings/parts_master.json`。正式附图来自可编辑源（Graphviz、Mermaid、draw.io、SVG 或 matplotlib 脚本），导出为白底黑线 PNG。`sheet_checksums.py build` 为每张附图记录 sha256。只有你记录“无需附图”时才可用 `drawings: none`。
- **`consistency-checker`**：运行引用基础、摘要、附图标记和附图检查，审查支持与术语，写出 `08-consistency/report.md`，状态为 `pass` 或 `blocked`。附图问题会让整套附图退回 `patent-drawings`。

## 6. Word 导出与最终文本包（技能 11）

![Word 导出与最终文本包](fig05_docx_export_and_final_package.png)

*图 5　导出输入、`build_docx.py` 的校验值保护、各法域输出文件和关口 G5。*

`patent-docx-export` 只在一致性报告为 `pass`（或你已逐项接受遗留问题）后运行。它重新计算每张 PNG 的 sha256；只要有一张不一致，就停止且不写出任何文件。CN 输出使用中文文件名（权利要求书.docx、说明书.docx、说明书摘要.docx、说明书附图.docx、摘要附图.docx）；US 和 PCT 输出 specification.docx、claims.docx、abstract.docx 和 drawings.docx。关闭 G5 只表示草稿内部完整，提交前仍需代理师审阅。

## 7. 复现图片

```bash
cd figures/verified_20261224/scripts
PYTHONDONTWRITEBYTECODE=1 python3 -B generate_figures.py /path/to/empty/output_dir
```

脚本需要 Python 3 和 Pillow，以及 Noto Sans CJK SC 和 DejaVu Sans Mono 字体。脚本不会覆盖已有 PNG，所以请指定一个空的输出目录。

## 延伸阅读

- [README.zh-CN.md](../../README.zh-CN.md) 和 [README.md](../../README.md)
- [shared/gates.md](../../shared/gates.md)、[shared/jurisdictions.md](../../shared/jurisdictions.md)、[shared/glossary_cn_en.md](../../shared/glossary_cn_en.md)
