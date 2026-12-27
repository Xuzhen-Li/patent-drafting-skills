# patent-drafting-skills

English | [中文](README.zh-CN.md)

This is a set of helper skills for AI coding agents that guides a researcher or engineer from a technical idea to a filing-ready **invention patent** draft. It supports three filing modes: a Chinese invention patent (发明专利), a US utility non-provisional application, and a PCT international application (国际申请).

The workflow interviews you about your invention, checks whether the subject matter is eligible, searches real prior art, and locks down the inventive points before anyone writes claims. Later skills draft the claims, description, abstract, and drawings, run a consistency check, and export Word files. Nothing is ever filed on your behalf.

Author: Xuzhen Li. License: MIT.

## Disclaimer

This tool provides drafting assistance, not legal advice, and using it does not create a patent-agent relationship. Always have a 专利代理师 (registered patent agent) or a patent attorney review your documents before filing. Patent office rules, fees, and forms change over time, so confirm the latest details on the official office website.

Never use these drafts to hide an earlier publication or a closely related reference. Making your invention public before filing can destroy novelty. In China, publishing your own paper beforehand is usually fatal, because 专利法 Art. 24 only offers a narrow six-month exception rather than a general grace period. In the United States, 35 U.S.C. § 102(b)(1) provides a one-year grace period for inventor disclosures. A PCT filing does not create its own grace period.

## Who it is for

This suite is built for researchers and engineers writing their first invention patent, including people who have a lab notebook full of results but no experience drafting patent claims. You remain the inventor throughout the process. The agent only writes down what you confirm, and it flags any missing details as `【待发明人确认】` or `[INVENTOR TO CONFIRM]`.

It is not a good fit for design patents (外观设计), freedom-to-operate opinions, litigation, or responding to office actions, as all of those fall outside this suite. Utility models (实用新型) appear only as a recommendation inside the Chinese eligibility screen rather than as a separate drafting track.

## How a draft moves

You begin with `patent-orchestrator`. It reads `patent.yaml` to see where things stand and sends you to the first unfinished stage. After you finish each stage, return to the orchestrator for the next step. Five human approval gates pause the workflow until you explicitly give the green light.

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
  g5 -->|yes| counsel["Registered patent agent reviews before filing"]
```

If `patentability-screen` finds that your subject matter is excluded, it can stop the workflow right there. You can skip `patent-drawings` only if you record `drawings: none` because figures are not needed to understand the invention. If a unity issue requires splitting the application, the workflow loops back to the inventive-point skill before any single claim set is written. Any drawing sheet that fails the visual check or its checksum goes back to `patent-drawings`, and the Word export step embeds those sheets and stops if any checksum no longer matches.

## Skills

| # | Skill | What it does | Main output |
|---|-------|----------------|-------------|
| 0 | `patent-orchestrator` | Status, routing, gates, jurisdiction switch | Status report |
| 1 | `patent-project-setup` | Create the project tree and, when old drafts exist, copy them read-only and score the earliest real gap | `patent.yaml`, `incoming/`, `intake_score.json` |
| 2 | `invention-disclosure-intake` | Interview you; origin tag and evidence grade on each feature and effect; invention lock | `00-disclosure/disclosure.md`, `fact_ledger.md` |
| 3 | `patentability-screen` | Eligibility (CN Arts. 2, 5, 25; US § 101). CN: invention vs utility model | `01-eligibility/screen.md` |
| 4 | `prior-art-search` | Real database searches, feature matrix, and whether one document shows every essential feature | `02-prior-art/search_log.md`, `feature_matrix.csv` |
| 5 | `inventive-point-finder` | 三步法 or US § 103; unity on a special technical feature; unverified effects left out | `03-inventive-points/inventive_points.md` |
| 6 | `claims-drafter` | Dependency sketch before sentences; one invention or a documented combination; fee warning, no claim ceiling | `04-claims/claims.md` |
| 7 | `description-writer` | Description, domain checklist, background admission pass, added-matter list, biology reminders | `05-description/description.md` |
| 8 | `abstract-writer` | CN abstract ≤ 300 characters, or US abstract ≤ 150 words | `06-abstract/abstract.md` |
| 9 | `patent-drawings` | Frozen parts master, editable-source sheets, sha256 per sheet | `07-drawings/parts_master.json`, `sheet_manifest.json` |
| 10 | `consistency-checker` | Opens each sheet; black-on-white and which figure shows each relationship | `08-consistency/report.md` |
| 11 | `patent-docx-export` | Word files with the sheets embedded; export fails if a checksum changed | `09-package/*.docx` |

Skills 0–5 take you from an initial idea to a locked inventive point, and skills 6–11 turn that locked foundation into filing documents. You can read the full specification for the suite in [docs/DESIGN.md](docs/DESIGN.md).

## Install

The install script links or copies each `skills/<name>` folder into your agent's skill folder inside your home directory (`$HOME`). By default, it uses `link` mode, which creates a shortcut instead of duplicating files. Running the same command a second time leaves a working install untouched, and link mode will not overwrite an existing real folder at the destination.

| Target | Flag | Directory |
|--------|------|-----------|
| Cursor | `--target cursor` | `$HOME/.cursor/skills` |
| Claude Code | `--target claude` | `$HOME/.claude/skills` |
| Codex | `--target codex` | `$HOME/.codex/skills` |
| All three | `--target all` | the three paths above |

```bash
chmod +x install.sh
./install.sh --target cursor
./install.sh --target claude --mode copy
./install.sh --target all --dry-run
./install.sh -h
```

Using `--mode link` (the default) creates a symbolic link to the skill folder. Using `--mode copy` copies the files instead, and running it again later replaces that skill folder's contents. Adding `--dry-run` prints what would happen without changing any files on your computer.

After installing, open a fresh agent session so your editor picks up the new skills. The `shared/` folder stays in this repository and is not copied into the agent directory, because each skill's `SKILL.md` already contains the steps it needs.

## Quick start

To start a Chinese invention patent, type:

```
我要写一个发明专利
```

The orchestrator sends you to `patent-project-setup` with the jurisdiction set to `CN`. You receive a Chinese 技术交底书 template, and the agent interviews you without locking the invention until you explicitly reply `发明人确认锁定交底`.

To start a US utility patent draft, type:

```
start a US patent draft
```

This follows the same workflow with the jurisdiction set to `US`, giving you an English disclosure form, a US eligibility checklist, and an obviousness worksheet instead of a Chinese grant conclusion.

To start a PCT international application, type:

```
起草一件PCT国际申请
```

This creates an English international draft. Let the agent know which national phases matter to you (China, the United States, or both), because it will not guess a list for you.

Before you begin, have a dedicated project folder ready on your computer for this invention. Also be careful not to paste unpublished data into any chat or channel you do not intend to keep private.

## Project layout

Running `patent-project-setup` creates the folder layout below, and each later skill writes only into its own assigned folder.

```
<project>/
  patent.yaml
  00-disclosure/     disclosure form, then the filled disclosure
  01-eligibility/
  02-prior-art/
  03-inventive-points/
  04-claims/
  05-description/
  06-abstract/
  07-drawings/
  08-consistency/
  09-package/
  incoming/          read-only copies of old drafts, when any
  LOG.md
```

The `patent.yaml` file tracks the project title, jurisdiction, applicant, inventors, technical field, disclosure flag, drawing flag, and the status of all five gates. `LOG.md` keeps a running, append-only record of what happened.

## Jurisdiction modes

Set `jurisdiction` to `CN`, `US`, or `PCT`. Generated documents follow that choice: Chinese for `CN`, and English for `US` and `PCT`. If you switch jurisdictions later, the approval gates reopen so you can review everything again. The agent does not automatically translate a locked Chinese claim set into a US claim set.

| | CN | US | PCT |
|---|----|----|-----|
| What you are drafting | 发明专利 | Utility non-provisional | International application |
| Claims | Two-part form with 其特征在于 when it fits | "Comprising" claims; Jepson form is optional | Two-part form where appropriate (PCT Rule 6.3) |
| Description | 技术领域、背景技术、发明内容、附图说明、具体实施方式 | 37 CFR 1.77 sections | PCT Rule 5, including the best mode the inventor actually states |
| Abstract | ≤ 300 characters, punctuation included; one 摘要附图 | ≤ 150 words (37 CFR 1.72(b)) | Preferably 50–150 English words (PCT Rule 8) |
| Grace period | Art. 24, four cases, six months (2020): public-interest first disclosure during a national emergency or extraordinary situation; an international exhibition sponsored or recognized by the Chinese government; a prescribed academic or technological meeting; disclosure by another person without the applicant's consent | § 102(b)(1), one year, inventor-linked disclosures | None in the Treaty; national law applies later |

For full document sets, drawing rules, and fee pointers, see [shared/jurisdictions.md](shared/jurisdictions.md).

Run prior-art searches only on official databases: [CNIPA search](https://pss-system.cponline.cnipa.gov.cn), [Google Patents](https://patents.google.com), [Espacenet](https://worldwide.espacenet.com), [The Lens](https://www.lens.org), [PATENTSCOPE](https://patentscope.wipo.int), and [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/).

Check current official fees directly at [cnipa.gov.cn](https://www.cnipa.gov.cn), [uspto.gov](https://www.uspto.gov), and [patentscope.wipo.int](https://patentscope.wipo.int). The skills do not hard-code fee amounts.

## Principles

1. Never invent experimental data, technical effects, or embodiments. Anything unknown stays clearly marked.
2. Every feature in the claims must be supported by the description (专利法 Art. 26, paragraph 4; 35 U.S.C. § 112(a)).
3. Maintain proper antecedent basis: any reference using 所述 / "the" / "said" needs an earlier introduction with 一种 / "a".
4. Reference signs in the description and the drawings must match one-to-one. Formal drawing sheets are exported as PNG files from an editable source, each with its own sha256 checksum. The export step embeds those exact bytes and stops if any hash has changed.
5. Every prior-art citation must point to a real document with a publication number and a link.
6. Check for any prior public disclosure before drafting, because grace periods do not work the same way across CN, US, and PCT filings.
7. Respect the five human gates: invention lock, prior-art review, inventive-point lock, claim-set lock, and final package. The agent cannot close a gate on its own. Passing the final gate means the draft is internally complete, but it still needs review by patent counsel before filing.

For exact gate phrases and rules on reopening gates, see [shared/gates.md](shared/gates.md). For Chinese–English patent terminology, see [shared/glossary_cn_en.md](shared/glossary_cn_en.md).

## Repository layout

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

All twelve skills live in this folder tree. Each skill consists of a `SKILL.md` file, along with `references/` or `scripts/` folders whenever that skill needs them. Instructions inside `SKILL.md` are written in English, with the Chinese legal term shown in parentheses the first time it appears. Chinese templates are used for `CN`, while English templates are used for `US` and `PCT`.

## License

This project is released under the MIT License, Copyright (c) 2026 Xuzhen Li. See [LICENSE](LICENSE) for details, and [CHANGELOG.md](CHANGELOG.md) for the release history.
