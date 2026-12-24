# patent-drafting-skills: illustrated beginner's guide

[中文版](README.zh.md)

This guide explains, step by step, how the twelve skills in this repository turn a technical idea into an invention-patent draft. It follows the repository README, [docs/DESIGN.md](../../docs/DESIGN.md), [shared/gates.md](../../shared/gates.md) and each skill's `SKILL.md`. The suite supports three modes: a Chinese invention patent (`CN`), a US utility non-provisional (`US`) and a PCT international application (`PCT`).

> The figures on this page are **teaching schematics**. They were drawn by the scripts in [`scripts/`](scripts/) from the repository documentation. They are not real patent files, not real search results and not examination decisions. Licences and checksums: [FIGURE_ATTRIBUTION_20261224.md](../../FIGURE_ATTRIBUTION_20261224.md).

Drafting assistance, not legal advice. A registered patent agent (专利代理师) or patent attorney reviews the package before filing. Nothing is filed for you.

## 1. The big picture

![Twelve skills and five human gates](fig01_suite_overview_and_gates.png)

*Figure 1. The twelve skills in order, and the five human gates.*

- Start at `patent-orchestrator` (skill 0). It reads `patent.yaml` and `LOG.md`, reports where the draft stands, and sends you to the first unfinished stage.
- Skills 1-5 take an idea to a locked inventive point. Skills 6-11 turn that lock into filing documents.
- After each stage you come back to the orchestrator.
- A **human gate** stops the pipeline until the inventor explicitly approves. Silence or "looks fine" does not close a gate.

| Gate | Name | Closes after | Suggested phrase |
|---|---|---|---|
| G1 | invention lock 发明锁定 | `invention-disclosure-intake` | 发明人确认锁定交底 / I confirm the invention lock |
| G2 | prior-art review 检索结果确认 | `prior-art-search` | 发明人确认检索结果 / I confirm the prior-art review |
| G3 | inventive-point lock 发明点锁定 | `inventive-point-finder` | 发明人确认发明点 / I confirm the inventive-point lock |
| G4 | claim-set lock 权利要求锁定 | `claims-drafter` | 发明人确认权利要求 / I confirm the claim-set lock |
| G5 | final package 最终文本包 | `patent-docx-export` | 发明人确认文本包 / I confirm the final package |

## 2. Set up the project (skill 1)

`patent-project-setup` creates `patent.yaml`, `LOG.md`, the folders `00-disclosure/` to `09-package/`, and a blank disclosure form. If you already have old drafts, it copies them read-only into `incoming/` and scores the earliest real gap in `intake_score.json`. Setup does not lock the invention.

## 3. From disclosure to inventive points (skills 2-5)

![From disclosure to inventive points](fig02_disclosure_search_inventive_points.png)

*Figure 2. Interview, eligibility screen, prior-art search and inventive points, with gates G1-G3.*

1. **`invention-disclosure-intake`** interviews you in three passes and writes `00-disclosure/disclosure.md`. Every feature in `fact_ledger.md` gets an origin tag (`user-confirmed`, `copied-from-file`, `summarized`, `suggested`, `open`). Every effect gets an evidence grade (`measured`, `experienced`, `directly-inferable`, `unverified`). Missing facts stay 【待发明人确认】 or [INVENTOR TO CONFIRM]. Then G1.
2. **`patentability-screen`** checks subject matter and practical applicability: CN 专利法 Arts. 2, 5 and 25; US 35 U.S.C. § 101. For CN it can recommend 发明专利, 实用新型, both, or neither. It can stop the flow.
3. **`prior-art-search`** runs real searches in official databases, keeps relevant documents with publication numbers and links, and fills `feature_matrix.csv` with `yes`, `partial`, `no` or `unknown`. An unread cell is `unknown`, not `no`. Then G2.
4. **`inventive-point-finder`** picks one closest prior art, lists distinguishing features, and applies the CN 三步法, US § 103, or PCT Article 33. It ranks inventive points, orders fallback positions, and records `unity_decision` (`one-invention`, `documented-combination`, or `split-pending`). `split-pending` stays unlocked. Then G3.

## 4. Claims, description and abstract (skills 6-8)

![Claims, description and abstract](fig03_claims_description_abstract.png)

*Figure 3. Claims drafting with a dependency sketch, the description and its review files, the abstract limits, and the jurisdiction table.*

- **`claims-drafter`** first writes `04-claims/dependency_sketch.md`; claim sentences come only after you say you have looked at it. CN independent claims use the two-part form with 其特征在于 by default; US claims prefer `comprising`. Dependent claims form a ladder from the fallback positions. `check_antecedent.py` checks antecedent basis (一种 / a first, 所述 / the later). `fee_note.md` warns about excess-claim fees but sets no claim ceiling. Then G4.
- **`description-writer`** writes `05-description/description.md` in the jurisdiction's section order, plus `support_matrix.md`, `admission_review.md`, `domain_review.md` and `added_matter.md`.
- **`abstract-writer`** writes `06-abstract/abstract.md`: CN at most 300 characters, US/PCT at most 150 words, checked by `check_abstract.py`.

## 5. Drawings and the consistency check (skills 9-10)

![Drawings and consistency check](fig04_drawings_and_consistency.png)

*Figure 4. Frozen parts master, editable sources, checksummed sheets, and the five checks in the consistency report.*

- **`patent-drawings`** freezes `07-drawings/parts_master.json` first. Formal sheets come from an editable source (Graphviz, Mermaid, draw.io, SVG or a matplotlib script) and are exported as black-on-white PNG. `sheet_checksums.py build` records a sha256 for each sheet. `drawings: none` is allowed only when you record that figures are not needed.
- **`consistency-checker`** runs the antecedent, abstract, numeral and sheet checks, reviews support and terms, and writes `08-consistency/report.md` with status `pass` or `blocked`. A drawing failure sends the whole set back to `patent-drawings`.

## 6. Word export and the final package (skill 11)

![Word export and final package](fig05_docx_export_and_final_package.png)

*Figure 5. Export inputs, the checksum guard in `build_docx.py`, output files by jurisdiction, and gate G5.*

`patent-docx-export` runs only after the consistency report is `pass` (or you accepted each open item). It recomputes each PNG sha256; if one differs, it stops and writes nothing. CN output uses the Chinese file names (权利要求书.docx, 说明书.docx, 说明书摘要.docx, 说明书附图.docx, 摘要附图.docx); US and PCT use specification.docx, claims.docx, abstract.docx and drawings.docx. Closing G5 means the draft is internally complete; counsel still reviews it before filing.

## 7. Reproduce the figures

```bash
cd figures/verified_20261224/scripts
PYTHONDONTWRITEBYTECODE=1 python3 -B generate_figures.py /path/to/empty/output_dir
```

The scripts need Python 3 with Pillow, and the Noto Sans CJK SC and DejaVu Sans Mono fonts. They refuse to overwrite existing PNG files, so give them an empty output directory.

## Where to read next

- [README.md](../../README.md) and [README.zh-CN.md](../../README.zh-CN.md)
- [shared/gates.md](../../shared/gates.md), [shared/jurisdictions.md](../../shared/jurisdictions.md), [shared/glossary_cn_en.md](../../shared/glossary_cn_en.md)
