#!/usr/bin/env python3
"""Generate the patent-drafting-skills teaching schematics (schematic only; no patent data).

Usage: PYTHONDONTWRITEBYTECODE=1 python3 -B generate_figures.py [output_dir]
Default output_dir is the parent folder of this script's folder. Existing files are never overwritten.
"""
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_helpers import Canvas, PAL, INK, MUTED, LINE, font  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
TAG = "Schematic / 教学示意图 - drawn from the repository docs, not a real patent file"


def out(name):
    return os.path.join(OUT, name)


# ---------------------------------------------------------------- fig 1
def fig1():
    c = Canvas(2100, 1380, "patent-drafting-skills: twelve skills, one drafting path",
               "从技术想法到可提交前审阅的发明专利草稿：12 个技能、5 道人工关口、CN / US / PCT 三种模式", TAG)
    # orchestrator bar
    c.box(70, 170, 1960, 110, "gray")
    c.text(100, 186, "0  patent-orchestrator", 30, True, PAL["gray"][1])
    c.text(100, 232, "Reads patent.yaml and LOG.md, reports status, routes to the first unfinished stage, enforces gates, switches CN / US / PCT.", 23, False, INK)
    c.text(1330, 186, "总控：报告进度、路由、把关、切换法域", 24, False, PAL["gray"][1])

    W, H, GAP = 300, 250, 32
    xs = [70 + i * (W + GAP) for i in range(6)]
    row1 = [
        ("1  patent-project-setup", "项目初始化", ["patent.yaml, folders,", "blank disclosure form", "old drafts -> incoming/", "(read-only copies)"], "blue"),
        ("2  invention-\ndisclosure-intake", "交底访谈", ["Interview in 3 passes", "disclosure.md", "fact_ledger.md", "origin tags + evidence grades"], "blue"),
        ("3  patentability-\nscreen", "客体筛查", ["Eligibility and", "practical applicability", "CN Arts. 2, 5, 25 / US § 101", "screen.md; can say stop"], "teal"),
        ("4  prior-art-\nsearch", "现有技术检索", ["Real database searches", "search_log.md", "feature_matrix.csv", "single-document novelty line"], "teal"),
        ("5  inventive-\npoint-finder", "发明点梳理", ["Closest prior art", "CN 三步法 / US § 103", "ranked points + fallbacks", "unity_decision"], "teal"),
        ("6  claims-drafter", "权利要求撰写", ["dependency_sketch.md first", "claims.md, claim_map.md", "fee_note.md (warning only)", "check_antecedent.py"], "purple"),
    ]
    row2 = [
        ("7  description-writer", "说明书撰写", ["description.md", "support_matrix.md", "admission_review.md", "domain_review, added_matter"], "purple"),
        ("8  abstract-writer", "摘要撰写", ["abstract.md", "CN <= 300 characters", "US / PCT <= 150 words", "check_abstract.py"], "purple"),
        ("9  patent-drawings", "附图制作", ["frozen parts_master.json", "figure_list, numerals.json", "editable source -> PNG", "sheet_manifest.json (sha256)"], "orange"),
        ("10  consistency-\nchecker", "一致性检查", ["antecedent, abstract,", "numerals, sheets, support", "one concept, one noun", "report.md: pass / blocked"], "orange"),
        ("11  patent-\ndocx-export", "Word 导出", ["09-package/*.docx", "embeds checked sheets", "stops on checksum mismatch", "build_docx.py"], "green"),
        ("Counsel review", "代理师审阅", ["Registered patent agent", "or patent attorney", "reviews before filing", "Nothing is filed for you"], "red"),
    ]
    y1, y2 = 330, 720
    for i, (en, zh, lines, col) in enumerate(row1):
        c.card(xs[i], y1, W, H, en, zh, lines, col, hsize=23, lsize=20)
        if i < 5:
            c.arrow((xs[i] + W + 3, y1 + H / 2), (xs[i + 1] - 3, y1 + H / 2))
    for i, (en, zh, lines, col) in enumerate(row2):
        c.card(xs[i], y2, W, H, en, zh, lines, col, hsize=23, lsize=20)
        if i < 5:
            c.arrow((xs[i] + W + 3, y2 + H / 2), (xs[i + 1] - 3, y2 + H / 2))
    # connector row1 -> row2 on the right
    c.elbow([(xs[5] + W / 2, y1 + H), (xs[5] + W / 2, 640), (xs[0] + W / 2, 640), (xs[0] + W / 2, y2 - 4)])
    c.text(1050, 604, "after the claim set is drafted, continue left to right  /  权利要求之后继续从左到右", 22, False, MUTED, anchor="ma")

    # gates
    gates = [
        (xs[1] + W / 2, "G1 invention lock", "发明锁定", "yellow"),
        (xs[3] + W / 2, "G2 prior-art review", "检索结果确认", "yellow"),
        (xs[4] + W / 2, "G3 inventive-point lock", "发明点锁定", "yellow"),
        (xs[5] + W / 2, "G4 claim-set lock", "权利要求锁定", "yellow"),
    ]
    gy = 1050
    for gx, en, zh, col in gates:
        pass
    c.text(70, 1010, "Five human gates (shared/gates.md). A gate closes only after the inventor explicitly approves; the decision is stored in patent.yaml and appended to LOG.md.",
           23, True, INK)
    c.text(70, 1044, "五道人工关口：只有发明人明确确认后才关闭；沉默或“看起来可以”不算确认。", 22, False, MUTED)
    gw = 360
    gxs = [70 + i * (gw + 30) for i in range(5)]
    gl = [("G1  invention lock", "发明锁定", "after skill 2"),
          ("G2  prior-art review", "检索结果确认", "after skill 4"),
          ("G3  inventive-point lock", "发明点锁定", "after skill 5"),
          ("G4  claim-set lock", "权利要求锁定", "after skill 6"),
          ("G5  final package", "最终文本包", "after skill 11")]
    for gx, (en, zh, when) in zip(gxs, gl):
        c.box(gx, 1095, gw, 120, "yellow", radius=40)
        c.text(gx + gw / 2, 1108, en, 24, True, PAL["yellow"][1], anchor="ma")
        c.text(gx + gw / 2, 1144, zh, 23, False, PAL["yellow"][1], anchor="ma")
        c.text(gx + gw / 2, 1180, when, 20, False, MUTED, anchor="ma")
    c.text(70, 1240, "Office-action responses, design patents, freedom-to-operate opinions and litigation are outside this suite.", 22, False, MUTED)
    c.text(70, 1272, "审查意见答复、外观设计、自由实施（FTO）意见和诉讼不在本套件范围内。", 22, False, MUTED)
    c.save(out("fig01_suite_overview_and_gates.png"))


# ---------------------------------------------------------------- fig 2
def fig2():
    c = Canvas(2100, 1300, "From disclosure to inventive points (skills 2-5)",
               "交底访谈 → 客体筛查 → 现有技术检索 → 发明点梳理（示意，不含真实专利文献）", TAG)
    cols = [
        ("2  invention-disclosure-intake", "交底访谈", "blue", [
            ("Pass A: problem, known approaches",),
            ("Pass B: solution, effects, embodiments",),
            ("Pass C: disclosures, applicant, inventors",),
            ("",),
            ("fact_ledger.md origin tags:", True),
            ("user-confirmed / copied-from-file",),
            ("summarized / suggested / open",),
            ("",),
            ("effect evidence grades:", True),
            ("measured / experienced",),
            ("directly-inferable / unverified",),
        ]),
        ("3  patentability-screen", "客体筛查", "teal", [
            ("CN: 专利法 Arts. 2, 5, 25",),
            ("US: 35 U.S.C. § 101",),
            ("PCT: national-phase flags",),
            ("",),
            ("each item: pass / fail /",),
            ("risk / unknown",),
            ("",),
            ("CN only: recommend 发明专利,",),
            ("实用新型, both, or neither",),
            ("",),
            ("can stop the flow", True),
        ]),
        ("4  prior-art-search", "现有技术检索", "teal", [
            ("freeze features F1, F2, ...",),
            ("keyword + IPC/CPC queries",),
            ("official databases only",),
            ("",),
            ("keep 10-20 relevant docs;",),
            ("fewer is fine, never pad",),
            ("",),
            ("matrix cells: yes / partial",),
            ("/ no / unknown",),
            ("",),
            ("in-force claims not reviewed",),
        ]),
        ("5  inventive-point-finder", "发明点梳理", "purple", [
            ("one closest prior art",),
            ("distinguishing features",),
            ("effects only if graded",),
            ("measured / experienced /",),
            ("directly-inferable",),
            ("",),
            ("CN 三步法 / US § 103 / PCT Art. 33",),
            ("ranked points, fallbacks",),
            ("broadest first",),
            ("unity_decision:", True),
            ("one-invention /",),
            ("documented-combination /",),
            ("split-pending (stays unlocked)",),
        ]),
    ]
    W, H, GAP = 470, 560, 40
    xs = [70 + i * (W + GAP) for i in range(4)]
    y = 190
    for i, (en, zh, col, lines) in enumerate(cols):
        c.card(xs[i], y, W, H, en, zh, lines, col, hsize=26, lsize=22)
        if i < 3:
            c.arrow((xs[i] + W + 4, y + H / 2), (xs[i + 1] - 4, y + H / 2))

    # gates under
    gy = 800
    c.box(xs[0], gy, W, 120, "yellow", radius=36)
    c.text(xs[0] + W / 2, gy + 16, "G1  invention lock  发明锁定", 25, True, PAL["yellow"][1], anchor="ma")
    c.text(xs[0] + W / 2, gy + 62, "发明人确认锁定交底", 23, False, INK, anchor="ma")
    c.box(xs[2], gy, W, 120, "yellow", radius=36)
    c.text(xs[2] + W / 2, gy + 16, "G2  prior-art review  检索结果确认", 25, True, PAL["yellow"][1], anchor="ma")
    c.text(xs[2] + W / 2, gy + 62, "发明人确认检索结果", 23, False, INK, anchor="ma")
    c.box(xs[3], gy, W, 120, "yellow", radius=36)
    c.text(xs[3] + W / 2, gy + 16, "G3  inventive-point lock  发明点锁定", 25, True, PAL["yellow"][1], anchor="ma")
    c.text(xs[3] + W / 2, gy + 62, "发明人确认发明点", 23, False, INK, anchor="ma")
    for i in (0, 2, 3):
        c.arrow((xs[i] + W / 2, y + H + 2), (xs[i] + W / 2, gy - 4), dashed=True)

    c.box(70, 970, 1960, 230, "gray")
    c.text(95, 988, "Rules that keep the record honest  /  保证记录真实的规则", 27, True, PAL["gray"][1])
    rules = [
        "Missing facts stay 【待发明人确认】 or [INVENTOR TO CONFIRM]; a suggested feature is never an essential feature.",
        "Every retained document has a publication number and a link that was opened; nothing is cited from memory.",
        "An unread matrix cell is unknown, not no. Combination analysis belongs to skill 5, not to the search.",
        "unverified effects are ignored in the inventive-point argument. A new closer reference reopens G2 and G3.",
    ]
    yy = 1036
    for r in rules:
        c.text(95, yy, "•  " + r, 22, False, INK)
        yy += 38
    c.save(out("fig02_disclosure_search_inventive_points.png"))


# ---------------------------------------------------------------- fig 3
def fig3():
    c = Canvas(2100, 1380, "Claims, description and abstract (skills 6-8)",
               "先画引用关系，再写权利要求；说明书支持每一项权利要求特征；摘要按法域限长", TAG)
    # claims
    c.box(70, 180, 1000, 800, "purple")
    c.text(95, 198, "6  claims-drafter  权利要求撰写", 30, True, PAL["purple"][1])
    steps = [
        "1  unity_decision: one-invention or documented-combination",
        "2  dependency_sketch.md before any claim sentence",
        "     inventor: 我看过引用关系 / I have looked at the sketch",
        "3  independent claims: CN two-part form with 其特征在于;",
        "     US preamble + comprising + body",
        "4  dependent ladder from fallback positions, broadest first",
        "5  antecedent basis: 一种 / a first, 所述 / the later",
        "6  multiple dependencies only in the alternative",
        "7  check_antecedent.py  (exit 0 required)",
        "8  claim_map.md and fee_note.md",
        "     (fee warning only, no claim ceiling)",
    ]
    yy = 258
    for s in steps:
        c.text(95, yy, s, 22, False, INK)
        yy += 40

    # claim tree sketch (illustrative)
    tx = 700
    c.text(880, 716, "dependency sketch (example shape)", 20, False, MUTED, anchor="ma")
    nodes = [(640, 732, "1"), (560, 820, "2"), (720, 820, "3"),
             (560, 908, "4"), (720, 908, "5")]
    for (x, y, n) in nodes:
        c.d.ellipse((x - 32, y - 32, x + 32, y + 32), fill="#FFFFFF", outline=PAL["purple"][1], width=3)
        c.text(x, y, n, 26, True, PAL["purple"][1], anchor="mm")
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 4)]:
        (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        c.d.line((x1 + dx / L * 30, y1 + dy / L * 30, x2 - dx / L * 32, y2 - dy / L * 32), fill=PAL["purple"][1], width=3)
    c.text(850, 850, "each dependent", 20, False, MUTED, anchor="ma")
    c.text(850, 878, "claim refers only", 20, False, MUTED, anchor="ma")
    c.text(850, 906, "to an earlier claim", 20, False, MUTED, anchor="ma")
    c.box(95, 760, 400, 180, "yellow", radius=30)
    c.text(295, 782, "G4  claim-set lock", 24, True, PAL["yellow"][1], anchor="ma")
    c.text(295, 820, "权利要求锁定", 23, False, PAL["yellow"][1], anchor="ma")
    c.text(295, 864, "发明人确认权利要求", 22, False, INK, anchor="ma")
    c.text(295, 898, "I confirm the claim-set lock", 19, False, INK, anchor="ma")

    # description
    c.card(1110, 180, 920, 440, "7  description-writer  说明书撰写", None, [
        "CN: 技术领域、背景技术、发明内容、附图说明、具体实施方式",
        "US: 37 CFR 1.77 sections;  PCT: Rule 5 headings",
        "",
        ("Checks written next to the description:", True),
        "support_matrix.md - each claim feature supported?",
        "admission_review.md - admission_scan.py flags",
        "domain_review.md - domain checklist, biology reminder",
        "added_matter.md - added_matter.py vs locked disclosure",
        "07-drawings/numerals.json - provisional numerals",
    ], "blue", hsize=28, lsize=22)
    c.arrow((1072, 400), (1106, 400))

    # abstract
    c.card(1110, 660, 920, 240, "8  abstract-writer  摘要撰写", None, [
        "CN abstract <= 300 characters (punctuation counted)",
        "US / PCT abstract <= 150 words",
        "no 其特征在于, no puffery; check_abstract.py exit 0",
        "CN: one 摘要附图 chosen from the drawing set",
    ], "teal", hsize=28, lsize=22)
    c.arrow((1570, 622), (1570, 656))

    c.box(70, 1010, 1960, 270, "gray")
    c.text(95, 1028, "Jurisdiction decides language and form  /  法域决定语言和格式", 27, True, PAL["gray"][1])
    heads = ["", "CN", "US", "PCT"]
    rows = [
        ("Draft language", "Chinese", "English", "English"),
        ("Claim form", "two-part, 其特征在于", "comprising (preferred)", "two-part where appropriate"),
        ("Abstract limit", "<= 300 characters", "<= 150 words", "preferably 50-150 words"),
        ("Inventive step", "三步法", "35 U.S.C. § 103", "PCT Article 33"),
    ]
    cx = [95, 520, 1000, 1500]
    for k, h in enumerate(heads):
        c.text(cx[k], 1076, h, 24, True, INK)
    for r, row in enumerate(rows):
        for k, v in enumerate(row):
            c.text(cx[k], 1116 + r * 38, v, 22, k == 0, INK)
    c.save(out("fig03_claims_description_abstract.png"))


# ---------------------------------------------------------------- fig 4
def fig4():
    c = Canvas(2100, 1300, "Drawings with checksums and the consistency check (skills 9-10)",
               "先冻结部件母版，再由可编辑源导出黑白附图；一致性检查逐张打开图片并核对 sha256", TAG)
    # drawings pipeline
    c.text(70, 175, "9  patent-drawings  附图制作", 30, True, PAL["orange"][1])
    steps = [
        ("parts_master.json", "frozen after the inventor", "confirms the part names"),
        ("figure_list.md +", "numerals.json", "one part, one number"),
        ("editable source", ".dot .mmd .drawio", ".svg or .py"),
        ("PNG sheet", "black lines on", "white ground"),
        ("sheet_manifest.json", "sha256 per sheet", "and per source"),
    ]
    W, H, GAP = 360, 170, 40
    xs = [70 + i * (W + GAP) for i in range(5)]
    for i, (a, b, d) in enumerate(steps):
        c.box(xs[i], 230, W, H, "orange")
        c.text(xs[i] + W / 2, 246, a, 25, True, PAL["orange"][1], anchor="ma", mono=False)
        c.text(xs[i] + W / 2, 296, b, 22, False, INK, anchor="ma")
        c.text(xs[i] + W / 2, 330, d, 22, False, INK, anchor="ma")
        if i < 4:
            c.arrow((xs[i] + W + 4, 230 + H / 2), (xs[i + 1] - 4, 230 + H / 2))
    c.text(70, 415, "Rejected: image-model bitmaps, traced art, invented structures or spectra. A curve or gel needs the inventor's data file.", 22, False, MUTED)
    c.text(70, 447, "不接受图像模型位图、描摹图、虚构结构或虚构谱图；曲线或凝胶图须来自发明人提供的数据文件。drawings: none 仅在发明人说明无需附图时可用。", 22, False, MUTED)

    # consistency
    c.text(70, 510, "10  consistency-checker  一致性检查  ->  08-consistency/report.md", 30, True, PAL["blue"][1])
    checks = [
        ("Antecedent + dependency", "引用基础与引用关系", ["check_antecedent.py", "04-claims/claims.md", "exit 0 required"]),
        ("Abstract", "摘要", ["check_abstract.py", "06-abstract/abstract.md", "exit 1 too long;", "exit 2 wording"]),
        ("Reference numerals", "附图标记", ["check_numerals.py", "description vs", "numerals.json", "one number, one name"]),
        ("Sheets", "附图本身", ["check_sheets.py", "opens every PNG,", "sha256, black on white,", "visual_look.json"]),
        ("Support + terms", "支持与术语", ["support_matrix.md", "one concept, one noun", "abstract adds no", "new noun"]),
    ]
    W2, H2, GAP2 = 370, 300, 27
    xs2 = [70 + i * (W2 + GAP2) for i in range(5)]
    for i, (en, zh, lines) in enumerate(checks):
        c.card(xs2[i], 570, W2, H2, en, zh, lines, "blue", hsize=25, lsize=21)

    c.box(70, 920, 960, 150, "green", radius=30)
    c.text(550, 940, "report status: pass  ->  patent-docx-export", 27, True, PAL["green"][1], anchor="ma")
    c.text(550, 990, "报告通过 → 进入 Word 导出", 24, False, INK, anchor="ma")
    c.box(1070, 920, 960, 150, "red", radius=30)
    c.text(1550, 940, "report status: blocked  ->  owner skill fixes", 27, True, PAL["red"][1], anchor="ma")
    c.text(1550, 990, "drawing failure: back to patent-drawings, rebuild the whole set", 22, False, INK, anchor="ma")
    c.text(1550, 1024, "报告被阻断 → 由对应技能修改；附图问题退回 9 并整套重建", 22, False, INK, anchor="ma")

    c.box(70, 1100, 1960, 110, "gray")
    c.text(95, 1116, "A script pass is not a legal clearance. Do not delete a claim feature or a numeral only to make a script exit 0.", 23, False, INK)
    c.text(95, 1156, "脚本通过不等于法律上合格；不得仅为让脚本退出码为 0 而删除权利要求特征或附图标记。", 23, False, INK)
    c.save(out("fig04_drawings_and_consistency.png"))


# ---------------------------------------------------------------- fig 5
def fig5():
    c = Canvas(2100, 1260, "Word export, checksum guard and the final package (skill 11)",
               "导出时重新计算每张附图的 sha256；不一致就停止，不写出任何文件", TAG)
    c.card(70, 190, 560, 330, "Inputs  输入", None, [
        "08-consistency/report.md = pass",
        "04-claims/claims.md",
        "05-description/description.md",
        "06-abstract/abstract.md",
        "07-drawings/*.png +",
        "sheet_manifest.json",
        "patent.yaml (jurisdiction)",
    ], "blue", hsize=28, lsize=22)
    c.card(770, 190, 560, 330, "build_docx.py  导出脚本", None, [
        "--jurisdiction cn | us | pct",
        "recomputes each PNG sha256",
        "compares with sheet_manifest",
        "adds [0001], [0002] ... to the",
        "description / specification",
        "embeds the checked sheets",
    ], "purple", hsize=28, lsize=22)
    c.arrow((632, 355), (766, 355))

    c.box(1470, 190, 560, 150, "green", radius=26)
    c.text(1750, 208, "exit 0: files written", 26, True, PAL["green"][1], anchor="ma")
    c.text(1750, 252, "CN / US / PCT package in 09-package/", 21, False, INK, anchor="ma")
    c.text(1750, 288, "退出码 0：写出文件", 21, False, INK, anchor="ma")
    c.box(1470, 370, 560, 150, "red", radius=26)
    c.text(1750, 388, "exit 1: checksum mismatch", 26, True, PAL["red"][1], anchor="ma")
    c.text(1750, 432, "nothing written; rebuild in patent-drawings", 21, False, INK, anchor="ma")
    c.text(1750, 468, "退出码 1：不写文件，回到附图技能重建", 21, False, INK, anchor="ma")
    c.arrow((1332, 300), (1466, 265))
    c.arrow((1332, 410), (1466, 445))
    c.text(1330, 540, "exit 2: missing files or python-docx not installed  /  退出码 2：缺文件或未安装 python-docx", 21, False, MUTED, anchor="ra")

    # outputs
    c.text(70, 590, "Output files by jurisdiction  /  各法域输出文件", 28, True, INK)
    c.card(70, 640, 960, 330, "CN  (A4, SimSun / 宋体)", None, [
        "权利要求书.docx",
        "说明书.docx",
        "说明书摘要.docx",
        "说明书附图.docx",
        "摘要附图.docx  (embeds abstract_figure)",
        "sheet_hashes.json",
    ], "orange", hsize=27, lsize=23)
    c.card(1070, 640, 960, 330, "US (Letter)  /  PCT (A4, same file names)", None, [
        "specification.docx",
        "claims.docx",
        "abstract.docx",
        "drawings.docx  (when PNG sheets exist)",
        "sheet_hashes.json  (when sheets embedded)",
        "",
    ], "teal", hsize=27, lsize=23)

    c.box(70, 1010, 1960, 160, "yellow", radius=30)
    c.text(1050, 1028, "G5  final package  最终文本包   -   发明人确认文本包 / I confirm the final package", 27, True, PAL["yellow"][1], anchor="ma")
    c.text(1050, 1076, "Closing G5 means the draft is internally complete. A registered patent agent or patent attorney reviews it before filing.", 23, False, INK, anchor="ma")
    c.text(1050, 1114, "关闭 G5 只表示草稿内部完整；提交前仍须由注册专利代理师或专利律师审阅。本套件不提交申请、不缴费。", 23, False, INK, anchor="ma")
    c.save(out("fig05_docx_export_and_final_package.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for f in (fig1, fig2, fig3, fig4, fig5):
        f()
