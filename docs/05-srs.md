# Brick 5 — SRS-Lite, Use-case Model and Domain Model · BackOnTrack

**Author:** Krists Putans (working alone) · **Product:** BackOnTrack — a mobile web checklist of a term's aid, registration and tuition-reimbursement deadlines for adult learners on campus · **File:** `docs/05-srs.md` · **Version:** 21 December 2026

---

## 0. Starting point

**Scoping decision (copied from Brick 3):** I cut the weekly-message generator (messages are sent by hand), postpone office details and "submitted" ticks to increment 2 only if increment 1 is live by 16 November, and simplify the next-step display to a single line of text per deadline.

**Harms carried from Brick 2:**
1. A wrong or outdated date makes a learner miss a deadline (→ NFR-04).
2. Personal data about learners leaks or is collected without need (→ NFR-02).
3. A learner with low vision cannot read the list (→ C-03).

**User stories** (fictional personas from Brick 1):

| ID | Story |
|---|---|
| US-01 | As a part-time evening student, I want to see the deadlines due this week, earliest first, so that I can deal with them before work. |
| US-02 | As a working learner whose employer pays tuition, I want to see every deadline of the term, so that I can plan my shifts around the busy weeks. |
| US-03 | As a returning learner on financial aid, I want each deadline to say in plain words what it is for, so that I know which ones apply to me. |
| US-04 | As a returning learner on financial aid, I want to see when each date was checked and where it comes from, so that I can trust it before I act. |
| US-05 | As a working learner, I want to see only the reimbursement deadlines, so that I am not distracted by ones that don't apply to me. |
| US-06 | As a working learner, I want to see the next step for each deadline, so that I know what to do after I submit. |
| US-07 | As a returning learner, I want to tell someone when a date looks wrong, so that it is fixed before others miss it. |
| US-08 | As the maintainer, I want to change a deadline quickly, so that the list matches the office's page the same day. |

**Tools and techniques**

| Tool / technique | Why |
|---|---|
| Git + GitHub | History of the brick; the `block5` tag marks the graded version. |
| Mermaid (in this file) | Use-case and class diagrams as text, drawn by GitHub, so they stay in sync with the requirements. |
| SRS-Lite pattern (ID · shall · source · verify) | Makes every requirement testable and traceable. |
| CRC cards (paper) | Quick way to find the analysis classes from the nouns. |
| IFPUG function points (average weights) | Second size estimate to compare with Brick 3. |

**AI use:** Claude (Anthropic) was used to draft the wording of this file and check the function-point arithmetic. The scope, requirements and counts were checked by me against Bricks 1–3.

---

## 1. Elicitation interview

I worked alone, so the interview was a role-play with a fictional interviewee: **"Dana"**, an evening-class adult learner who works full-time and receives employer tuition reimbursement. Answers are role-played from my Brick 1 user research, not from a real person.

| # | Type | Question |
|---|---|---|
| Q1 | Open | Walk me through the last time you nearly missed a university deadline. What happened? |
| Q2 | Open | How do you find out today what is due and where to send it? |
| Q3 | Closed | Do you check university pages on your phone or on a computer? |
| Q4 | Closed | Would you open a deadline page once a week if nobody reminded you? |
| Q5 | Probing | You said you "don't trust the dates" — what would make you trust one? |
| Q6 | Probing | When you say the forms are "confusing", which part — the name, the office or what happens next? |

**Three answers**
1. **Q2:** "I search my email for 'deadline' on Sunday night and check three different university pages. I never know if I've seen all of them." → US-01, US-02.
2. **Q5:** "If it says when someone last checked it and links to the real office page, I'd believe it." → US-04, FR-04, FR-05.
3. **Q6:** "The names — 'SAP appeal', 'FAFSA verification' — I don't know which ones are about me." → US-03, FR-03.

**One surprise:** the interviewee cared more about knowing *when a date was last checked* than about reminders. Trust came before convenience.

**Parked items** (outside the Brick 3 fence): personal reminders by email · office room numbers and opening hours · a list filtered to the learner's own student record.

---

## 2. Requirements (SRS-Lite)

### 2.1 Functional requirements

| ID | Requirement | Source | Verify |
|---|---|---|---|
| FR-01 | The system shall show the learner the deadlines that fall in the current week (Monday–Sunday), earliest first. | US-01, answer 1 | Set the phone date to Mon 19 Oct; only deadlines dated 19–25 Oct appear in the "This week" list, in date order. |
| FR-02 | The system shall show the learner every deadline of the current term in date order. | US-02, answer 1 | Count the term's deadlines in the data file; the "Whole term" view shows the same number, in date order. |
| FR-03 | The system shall show, for each deadline, a plain-language description of what it is for, of at most 12 words. | US-03, answer 3 | Check every deadline; none has a description over 12 words; a reader outside the project explains three of them correctly. |
| FR-04 | The system shall show, for each deadline, the date on which it was last checked against its source. | US-04, answer 2 | Record a check on 26 Oct; that deadline shows "checked on 26 Oct". |
| FR-05 | The system shall let the learner open the official office page from which each deadline was taken. | US-04, answer 2 | Open the source link of 5 random deadlines; each opens the office page that states that date. |
| FR-06 | The system shall let the learner see only the deadlines of one category (aid, registration or reimbursement). | US-05 | Choose "reimbursement"; every deadline shown has that category and none is missing. |
| FR-07 | The system shall show, for each deadline, one line stating the next step after it is submitted. | US-06 | Every deadline shows exactly one next-step line; deadlines without one show "no further step". |
| FR-08 | The system shall let the learner report that a deadline looks wrong, identifying which deadline. | US-07, Brick 2 harm 3 | Report deadline "Aid renewal"; the maintainer receives a report naming that deadline. |
| FR-09 | The system shall let the maintainer add, change or remove a deadline so that learners see the change after it is published. | US-08 | Change one date and publish; reload on a phone; the new date is shown. |
| FR-10 | The system shall mark a deadline as "passed" the day after its date and remove it from the "This week" list. | US-01 | Set the phone date to the day after a deadline; it shows "passed" and is not in "This week". |
| FR-11 | The system shall let the maintainer record that a deadline was checked against its source, with the date of the check. | US-08, US-04 | Record a check; FR-04's date updates for that deadline only. |

### 2.2 Non-functional requirements

| ID | Category | Requirement | Source | Verify |
|---|---|---|---|---|
| NFR-01 | Performance | The deadline list shall be readable within 3 seconds on a 4G mobile connection, for a term of up to 60 deadlines. | US-01, answer 1 (checks on the phone after work) | Stopwatch, 10 loads on a phone on 4G with 60 deadlines; all under 3 s. |
| NFR-02 | Security / privacy | The system shall store no personal data about learners: no names, email addresses, student IDs or per-person tracking. A mistake report shall carry only the deadline and the learner's description. | Brick 2 harm 2 and data note | Inspect the data file and every form field; open the browser's network panel during a report; no personal field is stored or sent. |
| NFR-03 | Usability | A first-time adult learner shall find the first deadline due this week in under 30 seconds without help. | US-01, answer 1 | 3 first-time testers, stopwatch; all 3 under 30 s with no hints. |
| NFR-04 | Reliability | At each weekly check, at most 1 of the published deadlines shall differ from its source page. | Brick 2 harm 1, interview surprise | Weekly comparison of every deadline with its source link; count the differences; at most 1. |
| NFR-05 | Maintainability | The maintainer shall be able to change one date and publish it in under 5 minutes by editing one data file, with no code change. | US-08 | Stopwatch from opening the data file to the change being live; under 5 min; `git diff` shows only the data file changed. |

### 2.3 Constraints

| ID | Constraint | Source | Verify |
|---|---|---|---|
| C-01 | Platform and money: the product runs as a static website on free hosting (GitHub Pages), with no server and no paid service. | Brick 3 fact 5 | The repository has no server code; the hosting plan shows no cost. |
| C-02 | Time: built by one developer with 3 h 40 min a week, finished by Sunday, 20 December 2026. | Brick 3 facts 1 and 2 | The `block5` tag and the live link are dated no later than 20 Dec 2026. |
| C-03 | Law and standards: the product meets WCAG 2.2 level AA and, as it runs on an EU campus, the GDPR. | Brick 2 harm 5, regulators | Automated contrast and structure check on every page; NFR-02's check for the GDPR. |

---

## 3. Use-case model

### 3.1 Actors
- **Adult learner** (primary) — reads the deadlines and reports mistakes.
- **Maintainer** — keeps the deadline list correct and publishes changes.
- **Office web page** (external system) — the official page each deadline comes from.
- **Email service** (external system) — carries mistake reports to the maintainer.

### 3.2 Use-case diagram

Drawn as a Mermaid flowchart so that GitHub renders it; the box is the system boundary.

```mermaid
flowchart LR
    L(["Adult learner"])
    M(["Maintainer"])
    W(["Office web page"])
    E(["Email service"])
    subgraph BackOnTrack
        UC1(("View this week's deadlines"))
        UC2(("Browse the whole term"))
        UC3(("Filter deadlines by category"))
        UC4(("Check a deadline at its source"))
        UC5(("Report a mistake"))
        UC6(("Update the deadline list"))
        UC7(("Record a date check"))
    end
    L --- UC1
    L --- UC2
    L --- UC3
    L --- UC4
    L --- UC5
    UC4 --- W
    UC5 --- E
    M --- UC6
    M --- UC7
    UC7 --- W
    E --- M
```

### 3.3 Fully-dressed use cases

#### UC-01 · View this week's deadlines
- **Primary actor:** Adult learner
- **Trigger:** The learner wants to know what is due this week.
- **Preconditions:** The deadline list of the current term is published.
- **Main flow:**
  1. The learner opens the BackOnTrack link.
  2. The system shows the deadlines dated in the current week, earliest first, each with its description, last-checked date and next step.
  3. The learner opens one deadline.
  4. The system shows its source link and its category.
  5. The learner leaves knowing what to submit and when.
- **Alternative flows:**
  - **2a.** No deadline falls in the current week: the system says "Nothing due this week" and shows the next deadline with its date.
  - **2b.** A deadline's date has passed: the system marks it "passed" and lists it under "Passed this week", not in the main list.
  - **2c.** The connection drops while loading: the system shows the last list the phone loaded, with the date it was loaded.
- **Postconditions:** The learner has seen every deadline of the current week; nothing is stored about the learner.

#### UC-05 · Report a mistake
- **Primary actor:** Adult learner
- **Supporting actor:** Email service
- **Trigger:** The learner believes a deadline is wrong.
- **Preconditions:** The learner is looking at a deadline (UC-01, UC-02 or UC-04).
- **Main flow:**
  1. The learner chooses "Report a mistake" on the deadline.
  2. The system asks what looks wrong, showing which deadline the report is about.
  3. The learner describes the problem and sends it.
  4. The system passes the report, naming the deadline, to the email service.
  5. The system confirms: "Thank you — this will be checked within 24 hours."
- **Alternative flows:**
  - **3a.** The learner sends an empty description: the system asks for at least one sentence and does not send.
  - **3b.** The learner types an email address or phone number in the description: the system warns that personal details are not needed and lets the learner remove them before sending.
  - **4a.** The email service cannot be reached: the system says the report was not sent and offers the maintainer's address to write to instead.
- **Postconditions:** The maintainer has a report naming the deadline; no personal data about the learner is stored.

#### UC-06 · Update the deadline list
- **Primary actor:** Maintainer
- **Trigger:** A mistake report arrives, or the weekly check finds a changed date.
- **Preconditions:** The maintainer has access to the data file.
- **Main flow:**
  1. The maintainer opens the deadline in the data file.
  2. The maintainer changes its date (or adds or removes a deadline) and its source link.
  3. The system checks that every deadline has a date, a description, a category, a next step and a source link.
  4. The maintainer publishes the change.
  5. The system shows the updated deadline to learners, with a new last-checked date.
- **Alternative flows:**
  - **3a.** A field is missing: the system names the deadline and the missing field and does not publish.
  - **3b.** The new date is outside the current term: the system asks the maintainer to confirm or correct it.
  - **4a.** Publishing fails: the live list stays unchanged and the maintainer is told the change is not live.
- **Postconditions:** The published list matches the data file; the change is recorded in the repository history.

---

## 4. Domain model

**CRC cards kept** (screens, buttons, the data file and the system itself thrown away): Term · Deadline · Category · Office · DateCheck · MistakeReport.

| Class | Responsibilities | Collaborators |
|---|---|---|
| Term | Knows its start and end dates and its deadlines. | Deadline |
| Deadline | Knows its date, description, next step and whether it has passed. | Term, Category, Office, DateCheck |
| Category | Groups deadlines of one kind (aid, registration, reimbursement). | Deadline |
| Office | Knows its name and the page that publishes its deadlines. | Deadline |
| DateCheck | Records when a deadline was compared with its source and the result. | Deadline |
| MistakeReport | Records which deadline a learner thinks is wrong and why. | Deadline |

```mermaid
classDiagram
    class Term {
        name
        startDate
        endDate
    }
    class Deadline {
        title
        dueDate
        description
        nextStep
    }
    class Category {
        name
    }
    class Office {
        name
        sourcePage
    }
    class DateCheck {
        checkDate
        matchesSource
    }
    class MistakeReport {
        reportDate
        description
    }
    Term "1" --> "1..*" Deadline : contains
    Category "1" --> "0..*" Deadline : groups
    Office "1" --> "1..*" Deadline : publishes
    DateCheck "0..*" --> "1" Deadline : verifies
    MistakeReport "0..*" --> "1" Deadline : questions
```

Every class traces to an FR: Term (FR-02) · Deadline (FR-01) · Category (FR-06) · Office (FR-05) · DateCheck (FR-04, FR-11) · MistakeReport (FR-08).

---

## 5. Function-point count

Average weights: EI 4 · EO 5 · EQ 4 · ILF 10 · EIF 7.

| Type | Elements | Count | Points |
|---|---|---|---|
| EI | add a deadline (FR-09) · change a deadline (FR-09) · remove a deadline (FR-09) · report a mistake (FR-08) · record a date check (FR-11) | 5 | 5 × 4 = 20 |
| EO | "This week" list with "passed" and days-left calculated from today's date (FR-01, FR-10) | 1 | 1 × 5 = 5 |
| EQ | view the whole term (FR-02) · view one category (FR-06) | 2 | 2 × 4 = 8 |
| ILF | Deadline (with its category and next step) · Term · DateCheck | 3 | 3 × 10 = 30 |
| EIF | Office web pages (read, maintained by the offices) | 1 | 1 × 7 = 7 |

**UFP** = 20 + 5 + 8 + 30 + 7 = **70** · **FP** = 70 × 1.00 (ΣF = 35) = **70**

*Recounted a second time with a spreadsheet: same five counts and the same total.*

**Comparison with Brick 3:** at about 50 lines per function point, 70 FP implies 70 × 50 = 3,500 lines, against 1,200 lines for the fenced increment 1 in my Brick 3 size list (2,700 for the whole product). I trust the Brick 3 list more for this product, because each of its pieces can be checked one by one, while the 50-lines rule assumes a typical web application with a server and database — BackOnTrack is a static page whose deadlines live in a data file, not in code.

---

## 6. Traceability matrix

| FR | User story | Use case | Test (Brick 7) |
|---|---|---|---|
| FR-01 | US-01 | UC-01 | |
| FR-02 | US-02 | UC-02 | |
| FR-03 | US-03 | UC-01, UC-02 | |
| FR-04 | US-04 | UC-04 | |
| FR-05 | US-04 | UC-04 | |
| FR-06 | US-05 | UC-03 | |
| FR-07 | US-06 | UC-01 | |
| FR-08 | US-07 | UC-05 | |
| FR-09 | US-08 | UC-06 | |
| FR-10 | US-01 | UC-01 | |
| FR-11 | US-08 | UC-07 | |
