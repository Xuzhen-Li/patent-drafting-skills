# patent-drafting-skills

[English](README.md) | 中文

这是一套给 AI 编程助手用的技能工具，帮助科研人员和工程师把脑子里的技术方案，一步步整理成可以送审的**发明专利**草稿。目前支持三种申请模式：中国发明专利、美国实用专利非临时申请（utility non-provisional），以及 PCT 国际申请。

整套流程会先通过访谈把你的技术细节问清楚，再做专利客体筛查、检索真实的现有技术、锁定核心发明点，之后才开始写权利要求。后面的技能会依次完成权利要求书、说明书、摘要、附图、一致性核对以及 Word 文件的导出。需要说明的是，本套件不会代替你向任何官方受理机构提交申请。

作者：Xuzhen Li。许可证：MIT。

## 免责声明

本套件只用于辅助起草，不构成法律意见，也不会与你建立专利代理关系。正式提交申请之前，请务必请专利代理师或专利律师审阅全套文件。官方的收费标准、表格和期限都会随时间变化，请以受理机构当时公布的最新内容为准。

切勿借助草稿隐瞒已经公开的事实或最接近的对比文件。申请日之前的公开很可能会破坏新颖性。在中国，发明人自己提前发表论文通常会带来致命影响，因为专利法第二十四条只规定了六个月的狭窄例外，并不是普遍宽限期。在美国，35 U.S.C. § 102(b)(1) 提供了与发明人有关的一年宽限期。至于 PCT 国际申请，条约本身并不额外创设宽限期。

## 写给谁

这套工具适合准备写第一件发明专利的科研人员和工程师，尤其是手里已经有实验记录、但还不熟悉怎么写权利要求书的人。整个过程中，发明人始终是你。AI 助手只记录你明确确认过的事实，遇到信息缺口时，会统一标成 `【待发明人确认】` 或 `[INVENTOR TO CONFIRM]`。

它不适合用来处理外观设计、自由实施（freedom-to-operate）意见、专利诉讼以及审查意见答复，这些都不在本套件的范围内。实用新型只会在中国客体筛查的建议中提到，并不单独作为一条撰写流水线。

## 草稿怎么往下走

使用时从 `patent-orchestrator` 开始。它会先读取 `patent.yaml` 查看当前进度，再把你引导到第一个尚未完成的阶段。每完成一个阶段，再回到编排器继续往下走。流程中设了五道人工确认闸门，在你明确同意之前，流水线会一直停住，不会擅自推进。

```mermaid
flowchart TD
  s0["0 patent-orchestrator"] --> s1["1 patent-project-setup"]
  s1 --> s2["2 invention-disclosure-intake"]
  s2 --> g1{"invention lock"}
  g1 -->|yes| s3["3 patentability-screen"]
  s3 --> s4["4 prior-art-search"]
  s4 --> g2{"prior-art review"}
  g2 -->|yes| s5["5 inventive-point-finder"]
  s5 --> g3{"inventive-point lock"}
  g3 -->|yes| s6["6 claims-drafter"]
  s6 --> g4{"claim-set lock"}
  g4 -->|yes| s7["7 description-writer"]
  s7 --> s8["8 abstract-writer"]
  s8 --> s9["9 patent-drawings"]
  s9 --> s10["10 consistency-checker"]
  s10 --> s11["11 patent-docx-export"]
  s11 --> g5{"final package"}
  g5 -->|yes| counsel["提交前由专利代理师审阅"]
```

如果 `patentability-screen` 发现你的方案属于被排除的客体，流程会直接停下来。只有当你确认附图对理解发明并不是必需的，才可以把 `drawings` 记为 `none`，从而跳过 `patent-drawings`。如果遇到单一性问题需要拆案，流程会先退回发明点技能，不会把多项发明混写在一套权利要求里。附图的视觉检查或校验和一旦没通过，也会退回 `patent-drawings` 处理。最后导出 Word 时会自动把附图嵌进去；如果发现校验和变了，导出就会立刻停止。

## 技能

| # | 技能 | 做什么 | 主要产出 |
|---|------|--------|----------|
| 0 | `patent-orchestrator` | 进度、路由、闸门、管辖切换 | 状态报告 |
| 1 | `patent-project-setup` | 建立项目目录；已有草稿时只读复制并标出最早的真实缺口 | `patent.yaml`、`incoming/`、`intake_score.json` |
| 2 | `invention-disclosure-intake` | 访谈；每项特征和效果标注来源与证据等级；发明锁定 | `00-disclosure/disclosure.md`、`fact_ledger.md` |
| 3 | `patentability-screen` | 客体筛查（中国专利法第二条、第五条、第二十五条；美国 § 101）。中国案比较发明与实用新型 | `01-eligibility/screen.md` |
| 4 | `prior-art-search` | 真实数据库检索、特征矩阵，以及是否有单篇文献公开了全部必要特征 | `02-prior-art/search_log.md`、`feature_matrix.csv` |
| 5 | `inventive-point-finder` | 三步法或美国 § 103；按特定技术特征做单一性；不用未验证的效果 | `03-inventive-points/inventive_points.md` |
| 6 | `claims-drafter` | 先写引用关系草图再写权利要求；一项发明或经记载的组合；官费提醒，不设条数上限 | `04-claims/claims.md` |
| 7 | `description-writer` | 说明书、领域清单、背景自认检查、超出交底的句子、生物技术提醒 | `05-description/description.md` |
| 8 | `abstract-writer` | 中国摘要不超过 300 字，或美国摘要不超过 150 个单词 | `06-abstract/abstract.md` |
| 9 | `patent-drawings` | 先冻结零部件总表，正式图来自可编辑源，每张图一个 sha256 | `07-drawings/parts_master.json`、`sheet_manifest.json` |
| 10 | `consistency-checker` | 打开每一张图；检查黑白线条，以及每项关系画在哪一张图上 | `08-consistency/report.md` |
| 11 | `patent-docx-export` | Word 中嵌入附图；校验和变了就失败 | `09-package/*.docx` |

技能 0–5 负责把零散的想法一步步收拢到锁定的发明点，技能 6–11 则把锁定后的结果整理成正式的申请文件。整套工具的详细设计规格可以查看 [docs/DESIGN.md](docs/DESIGN.md)。

## 安装

安装脚本会把每个 `skills/<name>` 文件夹以符号链接或复制的方式放到用户主目录（`$HOME`）对应的 AI 助手技能目录里。默认采用 `link` 模式，也就是创建快捷方式式的链接而不是重复复制文件。如果已经安装正确，再次运行同一条命令不会改动任何内容；`link` 模式也不会覆盖目标位置上原本存在的真实文件夹。

| 目标 | 参数 | 目录 |
|------|------|------|
| Cursor | `--target cursor` | `$HOME/.cursor/skills` |
| Claude Code | `--target claude` | `$HOME/.claude/skills` |
| Codex | `--target codex` | `$HOME/.codex/skills` |
| 三者都装 | `--target all` | 上面三个路径 |

```bash
chmod +x install.sh
./install.sh --target cursor
./install.sh --target claude --mode copy
./install.sh --target all --dry-run
./install.sh -h
```

`--mode link`（默认）会创建符号链接。`--mode copy` 会直接复制文件，以后再次运行时只替换对应技能文件夹里的内容。`--dry-run` 只在屏幕上打印将要执行的操作，不会真的改动硬盘上的文件。

安装完成后，请新开一个对话窗口，AI 助手才会识别到新装好的技能。`shared/` 目录会保留在当前仓库里，不会被复制进技能目录，因为每个技能自己的 `SKILL.md` 已经自带了所需的全部步骤。

## 快速开始

如果你想起草中国发明专利，直接对 AI 助手说：

```
我要写一个发明专利
```

编排器会自动进入 `patent-project-setup`，并把管辖模式设为 `CN`。接着你会拿到一份中文技术交底书模板，然后进入访谈环节。在你明确说出 `发明人确认锁定交底` 之前，发明内容不会被锁定。

如果你想起草美国实用专利草稿，可以说：

```
start a US patent draft
```

流程同样如此，只是管辖模式会切换为 `US`，提供英文交底书模板、美国客体筛查清单，以及按显而易见性标准（而不是中国授权结论）来整理的工作表。

如果你想起草 PCT 国际申请，可以说：

```
起草一件PCT国际申请
```

这会生成英文国际申请草稿。记得告诉 AI 助手你已经在考虑哪些国家阶段（中国、美国，或者两者都要），它不会替你凭空假定国家清单。

动手前建议先在电脑上为这件专利建好一个单独的文件夹。另外，不要把尚未公开的实验数据粘贴到你不打算长期保密的聊天渠道里。

## 项目目录

运行 `patent-project-setup` 后会自动生成下面的目录结构，后续各个技能只会往自己对应的文件夹里写文件。

```
<project>/
  patent.yaml
  00-disclosure/     空白交底书，然后是填好的交底书
  01-eligibility/
  02-prior-art/
  03-inventive-points/
  04-claims/
  05-description/
  06-abstract/
  07-drawings/
  08-consistency/
  09-package/
  incoming/          已有草稿的只读副本（有则建立）
  LOG.md
```

`patent.yaml` 用来记录专利名称、管辖模式、申请人、发明人、技术领域、公开情况、附图状态（`drawings`）以及五道闸门的状态。`LOG.md` 只会在末尾追加新记录，不会修改旧条目。

## 管辖模式

`jurisdiction` 可以设为 `CN`、`US` 或 `PCT`。选择 `CN` 时输出中文，选择 `US` 或 `PCT` 时输出英文。如果中途切换管辖模式，原本关闭的闸门会重新打开，方便你重新确认。AI 助手不会把已经锁定的中国权利要求擅自翻译成美国权利要求。

| | CN | US | PCT |
|---|----|----|-----|
| 起草对象 | 发明专利 | 实用专利非临时申请 | 国际申请 |
| 权利要求 | 合适时用两部分，连接词为「其特征在于」 | 通常用 comprising；Jepson 两部分写法可选 | 合适时用两部分（PCT 细则第 6.3 条） |
| 说明书 | 技术领域、背景技术、发明内容、附图说明、具体实施方式 | 37 CFR 1.77 的各节 | PCT 细则第 5 条，包括发明人实际说明的最佳实施方式 |
| 摘要 | 正文不超过 300 个字，标点计入；有图时附一幅摘要附图 | 不超过 150 个单词（37 CFR 1.72(b)） | 英文以 50 至 150 个词为宜（PCT 细则第 8 条） |
| 宽限期 | 专利法第二十四条，四种情形，六个月（2020年修正）：国家出现紧急状态或者非常情况时为公共利益目的首次公开；中国政府主办或者承认的国际展览会；规定的学术会议或者技术会议；他人未经申请人同意泄露 | § 102(b)(1)，一年，且与发明人的公开有关 | 条约本身没有；国家阶段适用各国法律 |

关于各模式的文件构成、附图规则和官费入口，详见 [shared/jurisdictions.md](shared/jurisdictions.md)。

做现有技术检索时，只使用官方或公开权威站点：[中国专利检索](https://pss-system.cponline.cnipa.gov.cn)、[Google Patents](https://patents.google.com)、[Espacenet](https://worldwide.espacenet.com)、[The Lens](https://www.lens.org)、[PATENTSCOPE](https://patentscope.wipo.int) 和 [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)。

官费请直接查询官网：[cnipa.gov.cn](https://www.cnipa.gov.cn)、[uspto.gov](https://www.uspto.gov) 和 [patentscope.wipo.int](https://patentscope.wipo.int)。技能本身不会把官费金额写死。

## 原则

1. 绝不编造实验数据、技术效果或实施例。不确定的地方就老老实实标出来。
2. 权利要求里的每一项技术特征，都必须在说明书里找得到依据（专利法第二十六条第四款；35 U.S.C. § 112(a)）。
3. 严格遵守先引基础：后面出现「所述 / the / said」之前，前文必须先用「一种 / a」引入过。
4. 说明书和附图里的附图标记必须一一对应。正式附图是从可编辑源文件导出的 PNG 图片，每张图都有对应的 sha256 校验和。导出 Word 时会直接嵌入这些字节，一旦发现哈希变了就立即停止。
5. 所有引用的现有技术都必须是能实际打开的真实文献，并附带公开号和链接。
6. 动笔之前先核实公开情况。中国、美国和 PCT 的宽限期规则各不相同，不能互相替代。
7. 严格执行五道人工闸门：发明锁定、检索复核、发明点锁定、权利要求锁定和最终文本包。AI 助手不能自己合上任何一道闸门。通过最终闸门只说明草稿在内部逻辑上已经完整，正式提交前仍然需要专利代理师审阅。

闸门确认用语和重新打开的规则详见 [shared/gates.md](shared/gates.md)。中英专利术语对照表见 [shared/glossary_cn_en.md](shared/glossary_cn_en.md)。

## 仓库目录

```
patent-drafting-skills/
  README.md
  README.zh-CN.md
  LICENSE
  CHANGELOG.md
  install.sh
  docs/DESIGN.md
  shared/
    jurisdictions.md
    gates.md
    glossary_cn_en.md
  skills/
    patent-orchestrator/
    patent-project-setup/
    invention-disclosure-intake/
    patentability-screen/
    prior-art-search/
    inventive-point-finder/
    claims-drafter/
    description-writer/
    abstract-writer/
    patent-drawings/
    consistency-checker/
    patent-docx-export/
```

全部十二个技能都放在这棵目录树里。每个技能包含一份 `SKILL.md`，有需要时会再配上 `references/` 或 `scripts/` 目录。`SKILL.md` 里的操作说明用英文撰写，中文法律术语会在第一次出现时用括号注明。`CN` 模式使用中文模板，`US` 和 `PCT` 模式使用英文模板。

## 许可证

本项目采用 MIT 许可协议，Copyright (c) 2026 Xuzhen Li，详见 [LICENSE](LICENSE)。版本变更记录见 [CHANGELOG.md](CHANGELOG.md)。
