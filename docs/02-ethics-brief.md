# Brick 2 — Stakeholder & Ethics Brief · BackOnTrack

**Author:** Krists Putans (working alone) · **Product:** BackOnTrack — a mobile web checklist of a term's aid, registration and tuition-reimbursement deadlines for adult learners on our campus (see Brick 1) · **File:** `docs/02-ethics-brief.md` · **Version:** 21 December 2026

---

## 0. Tools and AI declaration

| Tool | Why I chose it |
|---|---|
| Git + GitHub | Full history of the brief; the `block2` tag marks exactly what I handed in. |
| Visual Studio Code | Edits Markdown with a live preview, free, already on my laptop. |
| Markdown (this file) | Plain text in the repository — readable on GitHub without any extra tool. |
| ACM/IEEE-CS Software Engineering Code (short version) | The eight principles I cite on every row. |

**AI use:** Claude (Anthropic) was used to draft the wording of sections 1–4 from my Brick 1 product description and the case cards. I checked every stakeholder, harm and data item against BackOnTrack and am responsible for the content.

---

## 1. Station sentences (the three cases)

| Case | Q1 · Principle(s) broken, by whom | Q2 · The moment · what I would have done · what it would have cost me |
|---|---|---|
| **A · Therac-25** | The **company (AECL) and its sole developer** broke **Principle 3 Product** and **Principle 1 Public**: they removed the hardware interlocks and trusted software that was never independently reviewed or tested against the situations that hurt patients. | When the first hospital reported an overdose, an engineer could have tried to reproduce it instead of replying "not possible" — I would have asked to stop the machines until it was reproduced, at the cost of a fight with management and maybe my job (**Principle 4 Judgment**). |
| **B · Boeing 737 MAX** | **Boeing's management and engineers** broke **Principle 1 Public** by keeping MCAS out of pilots' manuals and training, and the **regulator's managers** broke **Principle 4 Judgment** by overruling their own technical experts. | When MCAS was made to rely on a single angle-of-attack sensor, an engineer could have filed a formal safety objection and told the regulator — I would have done it in writing, at the cost of the schedule, cost pressure from above and my career at the company (**Principle 1 Public** over **Principle 2 Client and Employer**). |
| **C · Equifax** | The **company and its IT management** broke **Principle 1 Public** and **Principle 5 Management**: nobody owned patching the dispute portal or renewing the inspection certificate, so the data of 147 million people who were never its customers was exposed. | When the March 2017 alert went round, the person who received it could have checked that the dispute portal was actually patched — I would have confirmed it on that system and taken it offline if not, at the cost of a weekend's work and an angry business owner (**Principle 3 Product**). |

**Common pattern:** in all three cases people **trusted something they had not tested** and **kept bad news from the people at risk** — exactly what **Principle 1 Public** says must come before the client, the employer and ourselves.

---

## 2. Stakeholder map

Rings around the product: users in the middle → client and operators → affected third parties → regulators and rules. Roles only, no real names.

| Group | Stakeholder (role) | What they want from BackOnTrack | What could hurt them |
|---|---|---|---|
| **Users** | Working adult learner whose employer pays tuition | See the reimbursement deadline before the last add day, and the next step after submitting. | A wrong date puts a hold on his account or loses him the reimbursement. |
| **Users** | Returning adult learner who is a single parent on financial aid | Know which forms apply to her, in plain words, and that aid must be renewed every year. | A wrong or missing renewal date costs her the aid; others learning she is on aid. |
| **Users** | Part-time evening student with a 9-to-5 job | Know when registration opens so evening sections don't fill before he can act. | Trusting the page over the registrar and missing an opening that changed. |
| **Client** | Student Services / adult-learner office (possible future owner) | Fewer missed deadlines and fewer students on hold. | A student-made page carrying wrong information in the office's name. |
| **Operators** | The developer on duty for the Monday date check | Ten minutes to check ~30 dates against each office's own page. | Being blamed when a date was wrong; a check that takes far longer than planned. |
| **Affected third parties** | Financial-aid and registrar office staff | Students who arrive with the right form at the right desk. | Queues of students sent to the wrong room or with the wrong form because of our page. |
| **Affected third parties** | HR staff at a learner's employer | Grades and receipts sent once, correctly, on time. | Receiving more personal information than they need (full transcripts, aid letters). |
| **Affected third parties** | Family member who shares the learner's phone | Nothing — they never use BackOnTrack. | Seeing the "submitted" ticks or messages and learning about the learner's aid or money. |
| **Regulators and rules** | GDPR (EU) — the product runs at our campus in the EU | Personal data only with a lawful basis (consent), kept to the minimum, deleted when no longer needed, with a way to withdraw. | — (the developer breaks it if the contact list is kept or shared beyond its purpose) |
| **Regulators and rules** | WCAG 2.2 level AA (W3C) | Text readable by screen readers, enough contrast, usable without colour alone. | — (learners with low vision are shut out if we ignore it) |
| **Regulators and rules** | The University's own policies (use of its name and logo, official communications) | No page that looks like an official university channel. | — (students treat our page as official and stop checking with the office) |

11 stakeholders: Users 3 · Client 1 · Operators 1 · Affected third parties 3 · Regulators and rules 3.

---

## 3. Harms & mitigations

| # | Harm | Who is affected | Likelihood (if we did nothing) | Mitigation | Principle |
|---|---|---|---|---|---|
| 1 | A date on the list is wrong or out of date, so a learner misses the aid renewal and loses her funding for the year. | Returning learner on financial aid; all users. | **Medium** — offices change dates during the term. | Monday date check against each office's own page; every date shows "checked on [date]" and a link to its source; a date that fails the check is hidden until fixed (Definition of Done check 1). | Product; Public |
| 2 | **(data)** The weekly message is sent to a WhatsApp group, so every recipient sees the others' phone numbers and learns who is an adult learner relying on aid. | Message recipients. | **High** — a group is the easiest way to send it. | Send only by email with all addresses in BCC, or by WhatsApp broadcast list, where recipients cannot see each other; written as a privacy requirement in Brick 5. | Public (privacy); Judgment |
| 3 | **(third party)** The page shows the wrong office, room or form, so office staff get queues of students at the wrong desk with the wrong paperwork. | Financial-aid and registrar office staff. | **Medium** | Each office entry shows its source link and either "confirmed by the office on [date]" or "not yet confirmed — check before you go"; a "report a mistake" link on every entry; corrections go live within 24 hours. | Public; Product |
| 4 | **(third party)** The "next step" for reimbursement tells learners to send their full transcript, so the employer's HR receives grades and aid details it does not need. | Employer HR staff; working learners. | **Low** | The next-step text names only the document the employer asks for (usually a grade report for the reimbursed course) and says "do not send aid letters or full transcripts". | Public (privacy); Client and Employer |
| 5 | A learner with low vision cannot read the list, because dates are shown in small grey text or only colour marks what is urgent. | Users with low vision or using a screen reader. | **Medium** | WCAG 2.2 AA as a requirement: real text (not images), contrast at least 4.5 : 1, "due this week" written in words as well as colour; tested with the phone's built-in screen reader before each release. | Public; Product |
| 6 | The page looks official, so learners stop checking with the university, and the University's name is used without permission. | All users; Student Services. | **Medium** | No university logo or colours; a banner on every page: "Student project — not an official university page. Always confirm with the office." | Public (honesty); Profession |

---

## 4. Data & privacy note

All examples are fictional. BackOnTrack holds as little personal data as I could manage:

| Data item | What is it? | Why do we need it? | How long do we keep it? | Consent and withdrawal |
|---|---|---|---|---|
| Contact for the weekly message | An email address (or phone number for a WhatsApp broadcast) of a learner who asked for the message, e.g. *alex.example@mail.test*. | To send this week's deadlines. | Until the person opts out, and deleted at the latest 7 days after the end of term. | Opt-in sign-up saying what it is for, then a confirmation email the person must click (so nobody can sign up someone else); withdraw by replying "STOP" — removed within 48 hours. |
| "Submitted" ticks | Which deadlines a user has marked as done. | To show what is still left (Increment 3). | Stored only in the browser on the user's own phone; we never receive it. Kept until the user clears it. | Ticking is the user's own action; a "clear all" button and clearing the browser delete it. |
| Poll answers | Two anonymous answers on the page (e.g. "Was this useful? yes/no"). | To learn whether the list helps. | Until the end of the course, then deleted. | Answering is optional; the poll asks for no name or contact, so there is nothing to withdraw. |
| Interview and lounge-test notes | What a learner said while trying the page, written without their name, e.g. "a student said the dates were too small". | To decide the next increment. | Until the end of the course, then deleted. | Asked out loud before we start; the learner can stop at any time and we delete that session's notes. |

**Who can see this data:** only me, in one private sheet that is not shared with anyone; the instructor sees counts and quotes without names.

**What we decided not to collect:** names, student ID numbers, which aid or reimbursement a learner receives, their employer, their grades, and page-visit tracking per person — we count clicks only.

---

## 5. Cross-team review

I worked alone and had no partner team, so no comments were exchanged. In their place I reviewed my own brief cold, a day after writing it, with the two questions of Appendix C:

| Comment (self-review) | Accept / Decline | What I changed |
|---|---|---|
| 1 · Risk I missed: anyone can type a friend's or colleague's email into the weekly-message sign-up, so a person who never asked for it starts receiving messages about aid deadlines — a third party affected without consent. | **Accept** | Section 4: sign-up now needs a confirmation email that the owner of the address must click before any message is sent. |
| 2 · Mitigation that would not work: "publish office details only after the office confirms them by email" (harm 3) — busy offices may never reply, so the page would show no office at all and fail the users. | **Accept** | Harm 3: details are published with their source link and a visible "not yet confirmed by the office" label until the office confirms. |

---

## 6. The engineer I want to be

### Krists

The case that stayed with me is Therac-25: the moment the company answered that an overdose was "not possible" instead of trying to reproduce it. That is the principle I would hold to even if it cost me, Public first: if someone reports that my product hurt them, I test it before I defend it. BackOnTrack is small, but it has the same trap. If a learner tells me a date on my list was wrong, the easy answer is "I checked it on Monday". The right answer is to recheck it with the office, fix it and admit it. The habit I will start this semester is to write down, for every feature, what I am trusting and what I have actually tested, and not to call anything "done" that has only been trusted. I also want to keep collecting less data than I could, because data I never hold cannot leak.
