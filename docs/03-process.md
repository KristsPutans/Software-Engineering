# Brick 3 — Process Decision Record, Life-cycle Map and First Estimate · BackOnTrack

**Author:** Krists Putans (working alone) · **Product:** BackOnTrack — a mobile web checklist of a term's aid, registration and tuition-reimbursement deadlines for adult learners on campus (Brick 1) · **File:** `docs/03-process.md` · **Version:** 21 December 2026

---

## 0. Tools and techniques

| Tool / technique | Why |
|---|---|
| Git + GitHub | History of every brick; the `block3` tag marks the graded version. |
| Markdown + Mermaid | The life-cycle map is written as text in this file, and GitHub draws it — no image to keep in sync. |
| Python (3 lines) and a phone calculator | Computed E, D and P twice with two different tools (Step 8). |
| Basic COCOMO (organic mode) | The cost model of the course: E = 2.4 × S^1.05, D = 2.5 × E^0.38, P = E ÷ D. |
| Decision record (context → drivers → options → decision → consequences) | Makes the choice checkable by someone who was not there. |

**AI use:** Claude (Anthropic) was used to draft the wording and check the arithmetic of this file. The product facts, the choice of model and the scoping decision are mine, and I recomputed every number.

---

## 1. Model Fair

I worked alone, so the Model Fair was done as a written exercise with the card I was dealt.

| | |
|---|---|
| **Model (card)** | Incremental |
| **Argument 1** | The core need of BackOnTrack is clear — "show me what is due this week" — but the details (which offices, which forms, the next step after submitting) are not. Incremental builds the clear core first and learns the details from real users. |
| **Argument 2** | Adult learners need something useful early: the riskiest assumption is whether they will open the page every week, and only a working first increment in front of them can answer it. |
| **Argument 3** | Each increment is a working, smaller product, so if the semester runs out, what exists still helps someone — a half-finished Waterfall project helps nobody. |
| **Biggest drawback** | It needs a stable architecture early: if the deadline data is stored badly in increment 1, increments 2 and 3 force rework. |
| **Rebuttal (from the Prototyping side)** | "Your users haven't seen anything yet — you don't know what the list should look like, so build a throw-away prototype first." |
| **My answer** | Partly accepted: the first step of increment 1 is a paper prototype of the list screen shown to two learners, then thrown away. But the core need is already clear, so a full prototyping process would spend the semester learning what I already know. |
| **Winning model** | Incremental, with a throw-away paper prototype of the deadline list first. |

---

## 2. Decision record

**Status:** Accepted (sole member, 21 December 2026).

### 2.1 Context — five checkable facts
1. One developer, working alone, with 100 min of Studio and 120 min of Home Sprint a week — **3 h 40 min a week for 14 weeks**.
2. The course deadline is **Sunday, 20 December 2026, 23:59**; Brick 5 (20 Oct), Brick 7 (3 Nov) and the Mid-Term (17 Nov) are fixed dates in between.
3. Campus offices **change deadline dates during the term**, so the content of the product changes after it is built.
4. Adult learners in evening classes can test something **every second Tuesday** (from Brick 1).
5. There is **no budget**: hosting must be free (GitHub Pages), and I can already build and publish a mobile web page alone.

### 2.2 Decision drivers (most important first)
1. Working software in front of real users early.
2. Tolerance for changing requirements and data.
3. Fits one person's 3 h 40 min a week.
4. Little paperwork.
5. Fits the brick calendar.

### 2.3 Options considered

| Model | Pros for BackOnTrack | Cons for BackOnTrack | Score vs drivers 1–5 (each 1–5) |
|---|---|---|---|
| **Waterfall** | Clear phases match the brick deadlines. · One design up front fixes the data model early. | Learners see nothing until December, too late to test the riskiest assumption. · Every changed office date or new form late in the term means re-opening a signed-off phase. | 1 · 1 · 3 · 1 · 4 = **10** |
| **Incremental** | A usable deadline list after the first increment. · New details (offices, next steps) are added once learners ask for them. | Needs a stable data format early or later increments force rework. · Planning several increments is overhead for one person. | 5 · 4 · 4 · 4 · 4 = **21** |
| **Prototyping** | Shows learners a screen in days, not weeks. · Good for finding what layout adult learners can read on a phone. | Quick code tends to stay and become the product. · The core need is already known, so most of the learning is not needed. | 4 · 4 · 3 · 4 · 2 = **17** |
| **Spiral** | Explicit loop for the riskiest assumption. · Each turn is evaluated with users. | Risk analysis on every turn is heavy for a solo 3 h 40 min week. · Its end date is hard to fix in advance, and mine is fixed (20 Dec). | 4 · 4 · 1 · 2 · 2 = **13** |

### 2.4 Decision
**I will use an incremental process with two increments after this brick, starting with a throw-away paper prototype of the deadline list, because the core need is clear but office dates and details keep changing, and evening learners can test a working piece every second Tuesday.**

### 2.5 Consequences

| | |
|---|---|
| **Gain 1** | Learners can use the "this week" list from mid-November, and the riskiest assumption is tested with real visits. |
| **Gain 2** | If time runs out, increment 1 alone is a working product. |
| **Cost 1** | With no full design up front, increment 2 (office details, ticks) may force me to change the deadline data format. **Action:** I fix the data format (one row per deadline: date, title, office, room, email, form, source link) in Brick 5, before writing code. |
| **Cost 2** | Planning and reviewing each increment takes hours from one person's small week. **Action:** each increment is planned in one 20-minute session with a fixed checklist, and reviewed at the Tuesday learner test, not in a separate meeting. |
| **Risk 3** | The paper prototype becomes the plan and is never tested again. **Action:** it is thrown away on the day increment 1 goes live. |

**I will revisit this decision if** increment 1 is not live at its link by **Monday, 16 November 2026**, or if two Tuesday tests in a row produce no change to the backlog.

---

## 3. Life-cycle map (22 September – 20 December 2026)

```mermaid
gantt
    title BackOnTrack — incremental life cycle
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Phases
    Concept and requirements with paper prototype :a1, 2026-09-22, 2026-10-19
    Increment 1 - this-week list and whole-term view :a2, 2026-10-20, 2026-11-16
    Increment 2 - office details and submitted ticks :a3, 2026-11-17, 2026-12-13
    Finishing workshops                                      :a4, 2026-12-01, 2026-12-15
    section Bricks and course dates
    Brick 1 (done)         :milestone, m1, 2026-09-29, 0d
    Brick 3                :milestone, m3, 2026-10-06, 0d
    Brick 5                :milestone, m5, 2026-10-20, 0d
    Brick 7                :milestone, m7, 2026-11-03, 0d
    Mid-Term               :milestone, mt, 2026-11-17, 0d
    Deadline               :milestone, md, 2026-12-20, 0d
    section IEEE 1074 groups
    Project management     :g1, 2026-09-22, 2026-12-20
    Pre-development        :g2, 2026-09-22, 2026-10-19
    Development            :g3, 2026-10-20, 2026-12-13
    Post-development       :g4, 2026-11-16, 2026-12-20
    Integral               :g5, 2026-09-22, 2026-12-20
```

**Process model vs life cycle:** the stages are concept → requirements → design → construction → test → operation; the incremental model runs design → construction → test once per increment, after one shared concept and requirements stage.

| IEEE Std 1074 group | Real activity in BackOnTrack | Date |
|---|---|---|
| Project management | Plan the two increments and the brick calendar (this record). | 6 Oct 2026 |
| Pre-development | Concept exploration: paper prototype of the list shown to two learners; decide on free hosting. | 13 Oct 2026 |
| Development | Build and test increment 1 (list, whole-term view, data file). | 20 Oct – 16 Nov 2026 |
| Post-development | Install increment 1 at the GitHub Pages link; weekly date check (operation and support). | from 16 Nov 2026 |
| Integral (whole project) | Acceptance tests per story, version control with Git, documentation in `/docs`. | 22 Sep – 20 Dec 2026 |

---

## 4. Numbers — first estimate and the gap

### 4.1 Size list

| Piece | Lines of code |
|---|---|
| "This week" deadline list screen | 400 |
| Whole-term view and term switch | 250 |
| Deadline detail (office, room, email, form) | 300 |
| "Submitted" ticks stored on the phone | 250 |
| Next-step display | 150 |
| Deadline data file and loader | 300 |
| Weekly-message generator (email, BCC) | 300 |
| Banner, accessibility fixes, "report a mistake" link | 150 |
| Tests (acceptance tests and the date-check script) | 600 |
| **Total** | **2,700 → S = 2.7** |

### 4.2 Compute (Basic COCOMO, organic)
- **E** = 2.4 × 2.7^1.05 = 2.4 × 2.84 = **6.8 person-months**
- **D** = 2.5 × 6.8^0.38 = 2.5 × 2.07 = **5.2 months**
- **P** = 6.8 ÷ 5.2 = **1.3 people**

### 4.3 Compare
**Capacity** = 1 member × 3.67 h/week × 14 weeks = **51.3 hours ≈ 0.3 person-months** (at about 152 hours per person-month, the course's 205 h = 1.35 PM). The same formula turns 0.3 person-months into only about 0.15 thousand lines.

**Gap sentence:** Basic COCOMO asks 6.8 person-months for my 2,700-line list and I have about 0.3; even increment 1 alone (list 400 + term view 250 + data file 300 + its tests 250 = 1,200 lines) still costs 2.4 × 1.2^1.05 = 2.4 × 1.21 = 2.9 person-months by the formula, so I build only increment 1, measure my real pace in it, and use that measurement — not the formula, which was not calibrated on a one-person static web page — to decide whether any of increment 2 fits before 20 December.

**Scoping decision (input to Brick 5):** I **cut** the weekly-message generator (messages are sent by hand), **postpone** office details and "submitted" ticks to increment 2 only if increment 1 is live by 16 November, and **simplify** the next-step display to a single line of text per deadline.

*Numbers recomputed with a second tool (Python and a phone calculator): same results to one decimal.*
