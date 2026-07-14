# Pre-Registration — TMB 2026 Module Evaluation (TMB + Sway)

---

## 1. Study Information

### 1.1 Title

Evaluating a required first-year open-inquiry module (TMB) and its optional
Sway component: a separate-sample pretest–posttest field evaluation.

### 1.2 Authors

- Paul Resnick (PI)
- Ben Wilkerson
- Demetri Morgan
- Simon Cullen

### 1.3 Description

TMB is a required online module completed by incoming University of Michigan
Ann Arbor undergraduates (both first-year and transfer students). Its goal is to foster a campus culture of open inquiry, which we define as approaching ideas with curiosity, even if they are controversial or flawed.
 
Specifically, the module has three student-level aims, each measured by a single
survey item (§4.2) — one about **recognizing disagreement** and two about
**engaging across it**:

- **(a) Recognizing peer disagreement.** Students should expect that Michigan
  students do not all think alike (the module's refrain: "Wolverines don't all
  think alike") — that on any given political or social issue, their peers hold a
  range of views rather than converging on one.
- **(b) In-class comfort.** Students should feel comfortable expressing their own
  view in class even when they believe most classmates and the professor
  disagree.
- **(c) Out-of-class seeking.** Students should be motivated to seek out
  conversations, outside class, with peers whose views are very different from
  their own. (The module's context centers political and social disagreement,
  though the item itself is worded generally.)

A subset of students additionally complete **Sway**, an optional,
voluntary, asynchronous conversation experience offered at the end of the
module. We expect that it will further increase (b) in-class comfort and (c) out-of-class seeking.

For evaluating the effects of the module on (a-c), we use a **separate-sample
pretest–posttest design** (Campbell & Stanley 1963, Design 12): different
randomly-assigned students are measured before vs. after, rather than the same
student twice. There is no untreated control group — every student completes the
module — so the design estimates a *pre-vs-post* shift, not a treated-vs-control
difference. 

The separate-sample pretest-posttest design removes the **within-person** demand effect of a single student answering the same question directly before and after a relatively short (45-minute) intervention. It does not remove a **post-treatment** demand effect — arm B answers immediately after a module whose refrain nearly restates H1 — which we register as a construct-validity limitation (§6). Because we expect a large number of students to complete the module (~8000), the loss of statistical power from between-subjects comparison is acceptable.

For evaluating the effects of Sway on (b-c), Sway does re-administer the two corresponding questions. However, data is shared between Sway and U-M only in anonymized, aggregate form, so we still conduct a between-subjects comparison of the mean difference pre-Sway vs. post-Sway.

### 1.4 Hypotheses

All hypotheses are **confirmatory** and correspond one-to-one with analyses
implemented and tested (against simulated data) in the frozen analysis code at
commit [`0634374`](https://github.com/presnick/tmb-eval/commit/06343749c1888b95327dace426f0212a6d3ccf90)
of the analysis repository (`tmb-eval`) before this registration is posted.

We measure three evaluation constructs (full wording and response formats in
§4.2): **Expected peer agreement**, elicited as a **0–100% probability estimate**,
and two 5-point Likert engagement items, **In-class comfort** and **Out-of-class
seeking**.

**Arms** (full detail in §2.3): **A** (≈50%) is measured *before* the module
(pre-survey); **B** (≈50%) is measured *after* (post-survey), with the evaluation
items placed **before** the conclusion's satisfaction block so the satisfaction
reflection cannot prime them.

#### Primary — TMB (module) effects

- **H1 — Expected peer agreement, TMB effect.** Students measured *after* the
  module estimate a **lower** probability that two randomly chosen Michigan
  students hold the same view on an issue people care about, than students
  measured *before*. That is, the module increases belief that peers disagree.
  Registered as a **decrease** in the mean estimated percentage, A vs. B. The
  quiz game (predict peer views, then see the actual spread) is the hypothesized
  mechanism.

- **H2 — In-class comfort, TMB effect.** Students measured *after* the module
  report higher comfort expressing a minority view in class than students
  measured *before* the module.
- **H3 — Out-of-class seeking, TMB effect.** Students measured *after* the
  module report greater intention to seek out, outside class, conversations with
  peers whose views are very different from their own than students measured
  *before* the module.

#### Primary — Sway marginal effects

Among Sway-completers, post-Sway vs. post-module baseline (conditional on the
Sway data exchange; mechanics in §5.4).

- **H4 — In-class comfort, Sway marginal effect.** Among Sway-completers,
  post-Sway in-class comfort is higher than completers' *post-module* baseline
  (the arm-B in-app answers, already module-treated), isolating Sway's
  contribution *on top of* the module.
- **H5 — Out-of-class seeking, Sway marginal effect.** Among Sway-completers,
  post-Sway out-of-class seeking is higher than completers' *post-module*
  baseline, isolating Sway's contribution *on top of* the module.

*Deliberately not registered: a combined module+Sway effect (arm-A completers,
pre-module baseline → post-Sway). It is more confounded than H4/H5 (longer
window, worse selection-on-trajectory) and adds no precision to the Sway
question; arm-A completers' post-Sway responses instead feed H4/H5 via the pooled
post-Sway estimate (§5.4), so its omission wastes no data.*

#### Descriptive-only (registered as non-inferential)

- Post-Sway pool equality across arms (A / B) — reported as the arm-invariance
  check that gates pooling for the Sway analyses H4/H5 (§5.4).
- Completion rate among *starters* by arm (A vs. B) — the assumption check for
  the completers-only exclusion rule (§5.5).
- **Sway-uptake rate among module-completers by arm (A vs. B)** — the assumption
  check for the Sway-baseline representativeness (§5.4). If materially differential,
  H4/H5 generalizability is caveated qualitatively.

#### Secondary confirmatory — conditional on a Registrar demographic release

The following are **confirmatory but conditional**: run *if and only if* an IRB +
data-steward-approved University Registrar demographic pull (§3.2, §4.4) is released
and linked to the TMB completer dataset. The trigger is **administrative** (a data
steward + the IRB approve the pull), fixed here as a pre-specified if-then rule, and
**not outcome-dependent** — so contingent confirmatory registration is legitimate
(OSF explicitly supports conditional/if-then confirmatory plans). If the file is not
released, these are reported as **not conducted**; the **primary H1–H5 do not depend
on them**, so the registration freezes independent of the RO/IRB outcome. These are a
**separate family** from H1–H5 (different estimand and, for the baselines, a
within-arm baseline contrast rather than a treatment effect); like H1–H5 they carry
**no family-wise correction** (§5.3). Every one is a **main effect** — no
`arm × group` interaction is registered (see the moderation-omission note, §5.7).

- **Baseline-comfort disparity hypotheses (estimand: arm A, untreated).** At
  baseline — arm-A completers, measured *before* the module — students in each group
  below report **lower in-class comfort** than their complement (self-censorship /
  belonging priors; the analysis is §5.1b):
  - **B-sex** — women report lower baseline in-class comfort than men;
  - **B-URM** — URM students (Black + Hispanic + Native American) lower than non-URM;
  - **B-intl** — international students lower than domestic;
  - **B-firstgen** — first-generation students lower than continuing-generation.
- **Covariate-adjusted module effect (ANCOVA), H1–H3.** The module effects H1–H3 are
  re-estimated adjusting **additively** for sex, race, international status, and
  first-generation status (§5.1a), reported **beside** the unadjusted estimate on the
  **same** subsample — a precision/robustness companion to the primary, making the
  **same** directional claim, not a replacement.

---

## 2. Design Plan

### 2.1 Study type

Field evaluation of an existing educational intervention. Randomized assignment
of *measurement timing* — before vs. after the module — not of treatment (every
student receives the module). No control group.

### 2.2 Blinding

Participants are not *told* their arm assignment or that survey timing varies
across students, and nothing in the UI surfaces it. We assume participants remain
unaware, though they could inspect network traffic or notice a difference from what another student sees; we treat effective blinding
as an assumption, not a guarantee. Assignment is deterministic (§2.4) rather than
experimenter-administered, so there is no experimenter-level allocation to blind.
Analyses are pre-specified in frozen code, removing analyst degrees of freedom.

### 2.3 Study design

**Campbell & Stanley (1963) Design 12 — Separate-Sample Pretest–Posttest.**
Notation for the primary pre-vs-post (pooled) contrast:

```
R  O   (X)      ← Arm A:  measured, then receives the module
R      X   O    ← Arm B:   receives the module, then measured
```

`R` = randomization, `O` = measurement, `X` = the module. Everyone receives `X`;
the parentheses in `(X)` mark that arm A also receives the module, but *after* its
measurement, so the module cannot have affected that (pre-module) measurement.

Two arms differing only in *when* the three evaluation items are asked:

- **Arm A (≈50%)** — evaluation items asked **before** the module, in the
  introduction stage (pre-survey).
- **Arm B (≈50%)** — evaluation items asked **after** the module, in the
  conclusion stage, placed **before** the universal post-completion satisfaction
  block.

The evaluation items are placed before the satisfaction block so that reflecting
on satisfaction cannot prime them; the reverse order is simply not used, so no
priming check is needed.

**Why not within-subject pre/post.** Asking the same student the evaluation
items before and after the module would cue the construct, anchor responses, and
prime consistency — contaminating the post measurement. Design 12 trades
paired-comparison power for clean between-subjects measurement.

**The Sway extension** applies the same separate-sample logic across an
organizational boundary at the *completer* level: the pre-side is our in-app
baseline for Sway-completers, the post-side is Sway's de-identified,
arm-stratified pool of post-Sway responses (§3, §5.4). It is **unpaired** — we
cannot link an individual's baseline to their own post-Sway answer.

### 2.4 Randomization

Arm is assigned round-robin at first login via a 1:1 alternating counter; analyses
are restricted to the invited roster. Because a small number of non-invited SSO
users share the counter, analyzed per-arm counts may differ modestly from exact
equality — but assignment is independent of student characteristics regardless, and
realized per-arm Ns are reported.

Arm-A baseline balance is reported as a check (§4.4 / §5.1a).

---

## 3. Sampling Plan

### 3.1 Existing data

No **outcome or response** data exist for the 2026 cohort at the time of
registration; registration is posted before the first cohort response. The
administrative Registrar covariate file (demographics only, no outcomes) was received
2026-07-07 and its marginal distributions were inspected **solely to reconcile the
registered coding maps** (§4.4) — it carries no outcome data and does not enter the
primary analyses.

### 3.2 Data collection procedures

The target population is **all incoming undergraduates to the U-M Ann Arbor
campus** — both first-year and transfer students — who are, in principle,
**required** to complete the module as part of onboarding. The **sole enforcement
mechanism is repeated email reminders** (no registration hold), so completion,
while expected of everyone, is not strictly guaranteed; a non-trivial share do not
finish (≈20% last year — see §3.3), a potentially **selective** source of
attrition (see §5.5). Evaluation items are embedded in the module
and timed by arm. The optional Sway experience is offered at the end; students who
accept complete it asynchronously and answer Sway's own post-survey, which carries
our two engagement items verbatim.

**Administrative demographics (conditional).** *Conditional on an IRB +
data-steward-approved University Registrar pull*, the TMB completer dataset will be
linked — by campus id / email, internally, before de-identification — to four
administrative fields: **sex, race/ethnicity, citizenship (domestic/international),
and first-generation status** (§4.4). This linkage is **internal** (no third party,
no new data collection from students) and is used only for the conditional
secondary-confirmatory and exploratory tiers (§5.1a, §5.1b, §5.7). The **primary
analyses (H1–H5) do not use it**, so their registration and freeze are independent
of whether or when the pull is released.

**Storage & handling.** These demographic fields are **never stored in the study
application database.** The Registrar roster is split at ingestion: the operational
roster uploaded to enroll invitees carries only name, campus id, email, and academic
career/plan, while the demographic columns are held solely in a restricted,
analysis-side file. At dataset construction they are linked to completer records by
campus id / email **before** identifiers are replaced by a salted one-way hash, and
only the coded demographic block — never the raw labels or identifiers — enters the
analysis dataset. Individual demographics are never released (restricted-access only,
§6).

**Sex is administrative sex as recorded by the Registrar**, and
is binary (female / male). The small unknown/unspecified code and every other missing
demographic value are coded as missing and handled **complete-case within each
analysis** (no imputation), with coverage reported. This administrative source carries
no non-binary or gender-identity measure — a limitation, not an analytic choice (§5.7).

### 3.3 Sample size

**Not chosen — determined by enrollment.** All incoming Ann Arbor undergraduates
are invited (~10,000 last year). With email-reminder-only enforcement, roughly
**80% complete** the module, giving an expected analysis **N ≈ 8,000 completers**,
allocated ≈50% / 50% to A / B (≈4,000 / 4,000). Per-arm analysis n is
**completers** in each arm: arm-A pre-measurements are restricted to students who
completed the module, matching arm B, which is intrinsically completers-only
(§5.5). The Sway analyses use only the Sway-completer subset — a
further, voluntary minority of completers (rate unknown pre-launch).

### 3.4 Sample-size rationale / power

Because N is fixed by enrollment, this is a *sensitivity* statement, not a
sample-size choice. For a two-sample mean contrast the variance is ∝ `1/n₁ +
1/n₂`; the 1:1 A/B split (N/2 vs N/2) gives variance **4/N** on the primary TMB
contrast — the best achievable at this N. The Sway contrasts (completers only) are
far smaller and are the binding power constraint (quantified below).

**Minimum detectable effect (MDE).** All figures are the standardized effect
(Cohen's *d*) detectable at **80% power** with **α = 0.05, two-sided** (§5.3). For
a two-sample mean contrast,

```
MDE(d) = (z_0.975 + z_0.80) × √(1/n₁ + 1/n₂) = 2.80 × √(1/n₁ + 1/n₂).
```

Because the confirmatory predictions are directional, a one-sided test at the same
α would give slightly smaller MDEs; we quote the two-sided figure as the
conservative bound.

*Primary TMB contrasts (H1–H3).* With the 1:1 split at N ≈ 8,000 completers
(n₁ = n₂ ≈ 4,000), MDE(d) = 2.80 × √(2/4000) ≈ **0.063** — a between-arm shift of
about **0.06 SD**. In raw units that is roughly **0.07 points** on the 1–5
engagement scale (illustratively assuming SD ≈ 1.1) or about **1.5 percentage
points** on the 0–100% expected-agreement item (assuming SD ≈ 25). These contrasts
are therefore effectively **power-unconstrained**: any substantively meaningful
effect is detectable, and a null is a genuine near-zero effect, not a power
failure (cf. the no-floor-rule note for H1 in §5.3). At 90% power the MDE rises
only to ≈ 0.072 SD.

*Sway-completer contrasts (H4/H5) — the binding constraint.* Sway uptake is
voluntary and its completer count *C* is unknown pre-launch, so the MDE is stated
as a function of *C*. The headline (pooled) contrast compares the arm-B completer
baseline (≈ *C*/2) against the pooled post-Sway pool (≈ *C*), giving
MDE(d) = 2.80 × √(3/*C*); the arm-B-only fallback (§5.4) uses ≈ *C*/2 on both
sides, giving 2.80 × √(4/*C*):

| Sway completers *C* (illustrative) | MDE (pooled), *d* | MDE (arm-B-only fallback), *d* |
|---|---|---|
| 500 | ≈ 0.22 | ≈ 0.25 |
| 1,000 | ≈ 0.15 | ≈ 0.18 |
| 2,000 | ≈ 0.11 | ≈ 0.13 |
| 4,000 | ≈ 0.08 | ≈ 0.09 |

The table rows are **illustrative anchors**; the registered quantity is the **formula**
— we compute the MDE at the *realized* per-arm n's from `pipeline.realized_mde`
(`(z_{1−α/2} + z_{0.8})·√(1/n_baseline + 1/n_post)`, α = 0.05 two-sided) rather than
reading a table row the realized *C* will never land on exactly.

Under low uptake (a few hundred completers) only a fairly large marginal effect
(*d* ≳ 0.2) clears significance, and even under the most optimistic uptake the
Sway contrast detects only moderate-or-larger effects (*d* ≳ 0.08). To keep the
"report descriptively when underpowered" commitment concrete rather than
rhetorical, we register the following rule for the Sway contrasts (H4, H5):

1. The realized completer count *C* is fixed at the close of data collection
   (§3.5); the **registered MDE** is the value the formula above yields at that
   realized *C* (the table is only an illustration), reported in the results. We do
   not choose *C*.
2. For each of H4 and H5 we report, **regardless of *C***, both the inferential
   test (§5.1) and the descriptive distribution with the top-box/top-2-box effect
   size and its 95% CI — the descriptive result never depends on the test clearing
   significance. *(Where the §5.3 ceiling rule applies to the Sway-completer
   baseline (§5.4), it supersedes: the inferential test is suppressed exactly as
   for the primary and the ANCOVA (§5.1a), and only the descriptive distribution is
   reported.)*
3. A **non-significant** Sway result is read as **inconclusive, not null**,
   whenever the registered MDE for the realized *C* exceeds a substantively
   meaningful effect (we treat *d* = 0.2 as that reference point); we say so
   explicitly rather than claiming Sway had no marginal effect. A null is reported
   as a genuine absence of effect only when the contrast was powered to detect a
   meaningful one.

### 3.5 Stopping rule

Data collection ends at the close of the cohort enrollment/onboarding window.
**No interim analyses, no optional stopping, no data-dependent sample-size
changes.** Analysis is run once, after the collection window closes.

---

## 4. Variables

### 4.1 Manipulated variables

**Survey timing (arm).** A = eval items pre-module; B = eval items post-module
(placed before the satisfaction block). This is the only manipulated variable; the
educational content is identical across arms.

### 4.2 Measured variables

**Three evaluation items.** The **expected peer agreement** item is a
**0–100% probability estimate** collected on a slider that **snaps to steps of 5**
(0-5-10-15...21 discrete levels, not truly continuous); we analyze it as a numeric score. The two
engagement items use a 5-point fully labeled Likert scale (**Strongly disagree /
Disagree / Neither agree nor disagree / Agree / Strongly agree**), coded 1–5.

| Construct | Item wording | Coding |
|---|---|---|
| **Expected peer agreement** (0–100% slider) | "Think of a political or social issue people care about. How likely are two random Michigan students to hold the same view on it?" | Higher % = expects more agreement / a monoculture. Module success = a **decrease** (recognizing peers disagree). The item references no one's own views — it asks how likely two *other* students are to agree *with each other* — so a student who feels in the minority against a perceived monoculture still gives a high estimate. |
| **In-class comfort** | "I would be comfortable expressing my views in a class discussion even if I thought my classmates and the professor disagreed." | High agreement = better |
| **Out-of-class seeking** | "Outside of class, I will seek out conversations with students whose views are very different from mine." | High agreement = better |

**In-module quiz game (intervention mechanism, not a registered outcome).** The
module's quiz game has students predict peer views and then shows them the actual
distribution. This feedback is the hypothesized mechanism that moves *expected
peer agreement* (H1); feedback to student about their in-game prediction accuracy is the intervention itself,
not a registered survey outcome, and is not analyzed as a dependent measure here.

**Satisfaction ("recommend")** — "Would you recommend this course to next year's
incoming class?" on a 5-point fully labeled scale (**Definitely no / Probably no
/ Maybe / Probably yes / Definitely yes**), coded 1–5. Asked of all arms in the
universal post-completion block; reported **pooled across arms** for
year-over-year trending, with the caveat that arm B answers it just after the
evaluation items (a possible mild order effect). Conditional on the demographic release, it also feeds an
**exploratory** satisfaction-by-group look (§5.7).

**Optional free-text** ("What did you like about this module?" / "What could be
changed to make it better?") — collected for qualitative program review, **not**
part of any registered inferential analysis.

### 4.3 Indices

No composite indices; each evaluation item is analyzed separately, none averaged.
The two engagement items are kept distinct because they target different settings
(in-class comfort vs. out-of-class seeking) and are treated as possibly divergent
rather than one construct. Expected peer agreement is a distinct construct
on a different (0–100%) scale.

### 4.4 Administrative covariates (conditional)

*Conditional on the IRB + data-steward-approved Registrar pull (§3.2).* Four
administrative variables, linked internally by campus id / email to TMB completers.
They enter only the conditional tiers (§5.1a, §5.1b, §5.7); H1–H5 never use them.
The **coding scheme below is registered now**; the exact raw-label → bucket
assignment was confirmed mechanically against the **delivered RO file** (received
2026-07-07; short labels reconciled in the frozen coding maps, so it is not a
researcher degree of freedom). Missing values are handled **complete-case within
each analysis**, with coverage reported.

| Variable | Source (RO column) | Registered coding |
|---|---|---|
| **Sex** | `Sex` | Administrative **sex** (not gender identity), binary female / male; the `U` unknown code and blanks → missing (not a third category). |
| **Race/ethnicity** | `Ethnic Group Descrshort` | **5-bucket** `race5` = {White, Asian, Black, Hispanic, Other/Multiple}; rare raw categories fold into **Other/Multiple** a priori, and the `Not Indic` ("not indicated") label → **missing**. For the baseline disparity contrast (§5.1b) a separate **URM** flag = Black + Hispanic + **Native American** (derived from the *raw* race, so the race5 folding of Native American into Other/Multiple does not drop it). |
| **Citizenship** | `Citizenship Status Descrshort` | Binary **international vs. domestic**: non-resident → international; **U.S. citizen and permanent resident → domestic** (registered call). |
| **First-generation** | `First Gen Undergraduate Stdnt Ind` | Included in the delivered pull; `Y`/`N` → first-generation vs. continuing-generation, blank → missing. |

**Category degrees of freedom are pinned:** the covariate set, the two race codings
(5-bucket for the ANCOVA; URM-vs-non-URM for the baseline contrast), and
missing-demographic handling are all fixed above. **No multi-way cells are formed** —
because no `arm × group` moderation is included (§5.7), no demographic *combinations*
are constructed in analysis and nothing is collapsed by combination size. The only
disclosure control is a small-cell **suppression** rule applied to *published
aggregate* demographic cells (**k = 10**, §6) — not a numeric inference floor; the additive ANCOVA never suppresses
(its covariates borrow strength, so no crossed cell is separately estimated).

---

## 5. Analysis Plan

### 5.1 Statistical models

For every hypothesis (H1–H5), the registered test is a
**two-sample Welch t-test** on the item's responses between the two relevant
groups (the engagement items on their 1–5 Likert scale; expected peer agreement
on its 0–100% scale), reporting: group means, SDs, n, the difference in means, its
95% confidence interval, and the p-value. All hypotheses predict an *increase*
except **H1**, which predicts a **decrease** in the estimated percentage (lower =
more recognition that peers disagree).

**Robustness checks (Likert items — H2, H3 and their Sway twins H4, H5).** Because
the two engagement items are 5-point Likert, we guard the t-test (which scores
1–5 as interval) against the ordinal-scaling critique:

- **Mann–Whitney U** — the registered robustness check, testing the same
  distributional-shift claim using ranks only (no equal-spacing assumption). The
  t-test remains the item of record; if M–W agrees, the effect is robust to
  scaling. **If the t-test is significant but M–W is not**, we report the
  discrepancy and treat the effect as *scaling-sensitive / suggestive* rather than
  confirmatory — a soft downgrade, not an automatic null (divergence is rare at
  this N and is itself informative). M–W is a lightweight rank-based check, used in preference to a full proportional-odds (ordinal-regression) model.
  *Implementation (frozen for reproducibility):* two-sided `mannwhitneyu`
  (scipy) with the **asymptotic** normal approximation — the method is fixed in
  advance rather than chosen from the realized data — using tie and continuity
  corrections. The tie correction is essential given the heavy ties in 5-point
  data; without it (e.g. a plain rank-sum) the variance would be wrong and the p-value
  materially off.
- **Difference in top-box (and top-2-box) proportions** — reported **with a 95%
  CI** (**Newcombe's 1998 score-based interval for a difference of proportions**,
  method 10, built from Wilson intervals — it retains nominal coverage and stays
  within [−1, 1] even when a top-box proportion sits near 1.0 on a ceiling item,
  where the Wald interval under-covers and can degenerate to zero width), for both
  engagement items, **regardless of outcome**, as descriptive
  effect-location and effect-size information (and, for in-class comfort,
  comparability to FIRE's `cf_inclass` top-box benchmark). This is **not** a
  hypothesis test and carries **no significance claim** — it is not part of the
  confirmatory family. The CI communicates precision honestly; a bare point
  estimate would not, but attaching a *test* would smuggle in an unregistered
  confirmatory claim. Pre-specifying it for both items and reporting it whatever
  the result removes any selection concern.

Both checks are computable for the Sway items from Sway's returned per-item pools
(ranks and proportions need the distribution, not individual linkage). The
percentage item (H1) is near-continuous (21 steps of 5 on 0–100, not a 5-point
Likert), so the ordinal-scaling critique that motivates the Mann–Whitney robustness
check does not apply and H1 needs no rank-based robustness check.

### 5.1a Secondary covariate-adjusted estimate (conditional confirmatory)

*Run iff the Registrar demographics are approved for use (§3.2, §4.4); otherwise reported as
not conducted.* For each module hypothesis **H1–H3** we additionally estimate the
module effect from an **additive covariate-adjusted model (ANCOVA)**:

```
outcome ~ arm + sex + race5 + intl + first_gen
```

fit by **OLS with HC-robust (HC1) standard errors**, complete-case over the four
covariates and both arms. The coefficient on `arm` is the **adjusted module effect
(B − A)**. It is reported **beside the unadjusted two-sample estimate (§5.1) computed
on the same complete-case subsample**, so the comparison isolates the effect of
adjustment from the effect of the subsample.

**Additive by design (`+`, not `*`).** The model contains **main effects only** —
no `arm × group` product terms. This is the entire content of the "no moderation"
decision (§5.7): with no crossing, no demographic combination is separately
estimated, so the ANCOVA is not destabilized by small cells (additive covariates
borrow strength across the sample). It makes the **same directional claim** as the
primary; it is a **precision/robustness** companion, **not a replacement**, and is
reported **regardless of result**. On a ceiling-flagged engagement item the ANCOVA
test is suppressed exactly as the primary test is (§5.3), keeping the two coherent.

### 5.1b Baseline-comfort disparity contrasts (conditional confirmatory)

*Run iff the Registrar demographics are approved for use.* The four baseline hypotheses
(**B-sex, B-URM, B-intl, B-firstgen**; §1.4) are each a **two-sample Welch contrast**
of **in-class comfort at baseline** — restricted to **arm-A completers** (the
untreated, pre-module estimand) — between the focal group and its complement,
reporting group means, the mean difference (focal − reference), its 95% CI, and the
p-value. Each is **directional** (focal group predicted lower) and **main-effect**
(a single-axis group contrast, no arm interaction). These are **well-powered** at the
arm-A completer N (single-axis MDEs ≈ 0.09 SD for sex to ≈ 0.14 SD for URM, against
priored gaps of 0.2–0.4 SD) and carry **no family-wise correction** (§5.3),
consistent with the primary. A group cell below the **k = 10** disclosure floor (§6)
is **suppressed in published output** — its cell size, mean, and test are all withheld —
and the contrast is reported as not conducted for that group. In-class comfort is the *only* construct with a
registered baseline-disparity **hypothesis**; the analogous baseline looks on the
other two constructs are **exploratory** (§5.7), the asymmetry being that the
in-class-comfort self-censorship prior is the one we hold a priori.

### 5.2 Transformations

None. Items are analyzed on their native scales (the two engagement items 1–5;
expected peer agreement 0–100%), with no sign-flipping. H1's hypothesized effect
is a *decrease* (lower = more recognition of peer disagreement); that is a
direction of effect stated in §5.1, not a recoding of the variable.

### 5.3 Inference criteria

- **α = 0.05**, two-sided, for all confirmatory tests.

- **Ceiling decision rule (engagement items; pre-registered).** For each
  engagement item and each contrast, compute the relevant **baseline** top-box
  proportion (arm A for A-vs-B contrasts; the Sway-completer baseline for Sway
  contrasts). If **baseline top-box ≥ 0.60** — a supermajority already at the top
  response, so ≤ 40% can move up and any real effect is heavily censored — the
  item is flagged `ceiling`: we report **only descriptive distributions** (counts
  at each scale point per group, with the top-box CI from §5.1) plus a note that
  the item saturated at baseline, and **no inferential test**. Otherwise we report
  the full inferential result. Both engagement items were chosen to try to avoid a
  ceiling. On a large U.S. national survey of college students (the Foundation for
  Individual Rights and Expression's College Free Speech Rankings, ~68,000
  respondents), a comparable item — comfort expressing a view on a controversial
  political topic in an in-class discussion — draws only ~11% top-box ("very
  comfortable"); our **in-class comfort** item is worded more demandingly (comfort
  *even when their classmates and the professor disagree*), so its top-box should
  run lower still and a ceiling is unlikely — the rule is a backstop there. For
  **out-of-class seeking**, national surveys asking incoming students how often
  they *expect* to interact across difference run ~85–90% in the top two
  responses (a severe ceiling); to reduce that, we worded our item around actively *seeking out*
  conversations with peers whose views are very different from one's own, but we have no
  pilot data or benchmark to confirm it worked, so the rule is a genuine safeguard.

- **No floor rule for H1 (expected peer agreement).** Unlike top-box censoring, a
  probability estimate has no principled floor: a low baseline could reflect
  genuine perceived diversity (multi-position issues → a reasoned sub-50% answer)
  or uncertainty resolved toward a low estimate, so any threshold would be
  arbitrary. We therefore register **no floor suppression** for H1 — we always
  report its test (mean difference + 95% CI) **alongside the baseline
  distribution**. If the effect is null and the baseline is already low, that is
  reported transparently and read as *the module did not move an already-low
  estimate*, a claim verifiable from the reported baseline. (At N ≈ 4,000/arm a
  null is a genuine near-zero effect, not a power failure.)

  *Slider design (anti-anchoring).* The 0–100% slider **registers no value until
  the student taps or moves it**; until then it shows a **grayed-out `0%`
  placeholder** (visually marked as not-yet-selected), and the student cannot
  advance without a deliberate placement — so there is no silent default (the item
  is genuinely forced-response; see §5.6). Because the placeholder is rendered
  greyed and uncommitted it is not a *chosen* value; but it does sit at the 0%
  (maximal-disagreement) end, so a residual anchoring pull toward 0% cannot be
  fully excluded. An exact 0% is logically implausible for
  this item (two random students are essentially never *literally* certain to
  differ), so deliberate 0% responses are expected to be rare.

  The **primary H1 test retains all deliberate placements** — no exclusion, since
  a hard threshold on a single endpoint would be arbitrary and would
  asymmetrically drop responses from the module's predicted-success direction. To
  confirm the result does not hinge on endpoint artifacts, we **pre-register one
  sensitivity analysis**: re-run the H1 contrast excluding exact-0% responses, and
  report the exact-0% rate in each arm. If the sensitivity estimate agrees with
  the primary (the expected case, given the anti-anchoring design), robustness is
  confirmed; if they diverge, we report both and interpret the divergence rather
  than privileging either. The full baseline distribution is reported alongside
  both.

- **Multiplicity — no family-wise correction, by design.** We register the five
  confirmatory hypotheses (H1–H5) as **standalone directional claims**, each
  reported with a point estimate, 95% CI, and exact two-sided *p*, and each
  interpreted on its own merits. We do **not** apply a family-wise or FDR
  correction, for three reasons:

  1. **There is no disjunctive success criterion.** Family-wise correction guards
     against inflated error when a single "the program worked" verdict rides on
     *any* of several tests clearing threshold. We make no such composite claim —
     each hypothesis is answered separately, so the quantity a correction would
     protect (the universal-null error rate) is not one we ever assert against.
     This is the Rubin (2021, *Synthese*) position: adjust for the disjunction,
     not for individually-interpreted hypotheses.
  2. **H1–H5 are not one family.** H1–H3 estimate the *module* effect on the full
     cohort (A vs. B); H4–H5 estimate *Sway's marginal* effect on a different,
     self-selected population (completers). Different intervention, different
     population, different estimand — collapsing them into a single correction
     family is not conceptually warranted.
  3. **A correction would mis-target the tests.** At N ≈ 4,000/arm the module
     contrasts (H1–H3) are powered to MDE *d* ≈ 0.06, so they clear even a
     Holm-adjusted 0.01 threshold trivially if the effect is real; a correction
     costs them nothing. Its only bite would fall on H4–H5, the small-*n* Sway
     completer contrasts — already the most hedged, generalizability-limited
     claims in this document.


### 5.4 The Sway comparison in detail

Sway carries the two engagement items verbatim in its post-survey, which is
**forced-response**. Sway returns to us: (1) a **per-user completion flag** (no
response content) — set **if and only if** that user's responses are included in
the returned pool, so completion and pool-inclusion are the same event (the
biconditional the §5.6 integrity check relies on). 
And (2) **de-identified,
arm-stratified response pools** — one distribution per arm (A / B) per engagement
item, with no individual identifiers. Sway's consent terms preclude returning
identifiable responses, so the analysis is necessarily **unpaired**.

The completion flags are keyed by the **raw referral email** we sent Sway (for
invitees, `uniqname@umich.edu`); the whole returned file is **encrypted** in transit
(asymmetric — we provide Sway a public key). On ingest we decrypt, then normalize
(trim + lowercase) and salted-hash the email with **our** secret salt — the same hash
the in-app export applies — so the flags join to the in-app rows by hash value while
the canonical artifact we keep is de-identified. The salt is ours alone and is never
shared with Sway (it is the sole de-identifier of the canonical artifact); the raw
encrypted return is treated as restricted, mirroring the §6 data-availability posture.

**H4 and H5 are the registered Sway analyses — the marginal effect of Sway, one per
engagement item (in-class comfort, out-of-class seeking).** For each item the estimand
is the change among Sway completers, **(post-Sway mean) − (pre-Sway baseline)**. The
data are **asymmetric across the two sides**, and that asymmetry dictates which arms
each side uses:

- **Baseline (pre-Sway) — arm-B completers only (no pooling possible).** The only
  post-module in-app measurement exists for **arm B** (arm A is measured *pre*-module),
  so the pre-Sway level can only be read from **arm-B** Sway-completers' post-module
  answers — there is no arm-A post-module reading
  to pool. This is the correct baseline for the **arm-B** marginal effect by
  construction. Reading it as the baseline for the *whole* (arm A + B) Sway-completer
  pool is a generalizability **assumption**: arm is randomized, but
  **Sway uptake is post-randomization**, and arm-B respondents answer S2/S3 immediately
  *before* the Sway offer — which could nudge their uptake relative to arm A, leaving
  arm-A completers' (unobserved) baseline different from arm-B's. We therefore
  **register a Sway-uptake-by-arm descriptive check** (uptake rate among
  module-completers, A vs B; §1.4). If uptake is materially differential, we report it
  and **caveat H4/H5 generalizability** to the pooled pool — a qualitative caveat, not
  an analysis fork (the arm-B baseline is unchanged; cf. §5.6's missing-data caveat).
- **Post-Sway — pooled across arms A / B for precision.** Sway measures *every*
  completer after Sway (both arms), returning arm-stratified A / B pools. By the
  post-Sway point all completers share the same treatment history (module → Sway)
  regardless of arm, so the two pools should be exchangeable — we therefore **pool them
  into a single estimate to gain precision** (arm B alone is the small-*n* bottleneck;
  adding arm A's completers tightens the estimate). The pooling is **conditional on a
  per-item arm-invariance check**: pre-registered rule — pool unless the check detects
  an arm difference (p < 0.10 OR an arm gap > 0.1 SD); otherwise fall back to the
  **arm-B pool only**.
  *Why these thresholds are deliberately lax toward flagging a difference:* here
  the convenient answer (equivalence → pool) is the null, so the risk to guard
  against is *falsely* concluding equivalence. Both thresholds are therefore
  tuned to detect a difference more readily than a conventional test would — the
  loose α = 0.10 (vs. 0.05) makes the difference-test easier to trip, and the
  0.1-SD magnitude gate is a power-independent backstop that blocks pooling on a
  materially large arm gap even when the underpowered test fails to reach
  significance. Either signal keeps us in the safe fallback. That fallback costs
  us only precision, not validity: **arm B is the correct headline baseline
  regardless**, so pooling arm A in is a precision bonus we take only when exchangeability
  is clean. The check is underpowered at small completer n, so this is a stated
  judgment rule, not proof of exchangeability. *Pinned specifics (matching the code):*
  (1) the p-value is a **two-sided Welch t** on the two arm pools; (2) the 0.1-SD gap
  denominator is the **classic pooled two-sample SD**; (3) gating is **per item** — H4
  may pool while H5 falls back, and vice versa; (4) in the degenerate case where either pool is **empty**, the
  check cannot run and we take the arm-B-only fallback.
- **Test:** two-sample (unpaired) comparison of the pooled post-Sway estimate
  against the arm-B post-module baseline, per engagement item.

Why the pools are returned arm-stratified: we need the per-arm breakdown to *run*
the arm-invariance check before pooling (and to fall back to arm-B-only if it
fails). The ceiling/floor rule (§5.3) applies to the **Sway-completer** baseline,
which may differ from the full-cohort baseline.

**Unpaired cost.** Even though each Sway completer answers the in-class comfort and out-of-class seeking questions both prior to and after completing Sway, limited data sharing between U-M and Sway means that we are not able to match a single student's response before and after Sway. Without that linkage we cannot difference within-person, so the analysis is unpaired and its standard error on the mean change is wider than a paired design would yield (a paired design cancels stable between-person variation, shrinking the SE in proportion to the pre/post correlation). The CIs we report are correspondingly wider; we do not attempt a paired or covariate-adjusted reconstruction, which the aggregate return does not support. (The flip side — that the unpaired design also blunts any within-person retest/consistency bias from the double-ask — is discussed as a limitation in §6.)

### 5.5 Data exclusion

- Responses from test/staff/visitor accounts (flagged in our data) are excluded.
- In-app evaluation items are forced-response, so completers have no missing item
  values (see §5.6); the only exclusion below is at the completion (unit) level.
- **Completers only, symmetrically across arms.** Arm B is intrinsically
  completers-only (only finishers reach the post-survey), so we mirror it on arm
  A: arm-A students who answered the pre-survey but did **not** complete the
  module are **excluded**. Both sides of every TMB contrast are then the same
  subpopulation (completers), differing only in measurement timing — removing the
  selection asymmetry of comparing all arm-A starters against arm-B completers.
  (This makes the TMB effect a *completer* effect; see §6.)
- **Assumption + check (symmetric detection, directional response).** The symmetric
  restriction is clean only if arm does not affect completion. We test it by comparing
  **completion rates among *starters*** (students who began the module) across arms —
  A-starters vs. B-starters; non-starters are irrelevant (they experienced no arm
  difference and appear in no measurement). We detect a **material gap — at least 5
  percentage points (absolute)** — in **either** direction and respond asymmetrically:
  - *Arm A materially below arm B* (the **expected** direction — the intro-placed items
    driving differential dropout, consistent with the registered monotonicity below):
    arm-A completers become a more-selected subset; we report the differential rate and
    apply a pre-specified **differential-attrition bound (Lee 2009 trimming bounds)** to
    the affected contrasts, framing the headline within those bounds rather than at the
    point estimate.
  - *Arm B materially below arm A* (the **reverse** direction, which **violates** the
    registered monotonicity): we do **not** bound — Lee bounds are valid only under the
    registered monotonicity direction, and letting the data choose the direction would
    itself be a researcher degree of freedom. We instead report the differential, flag
    the affected TMB contrasts as **not cleanly identified**, investigate for a
    data/pipeline error, and caveat the point estimates.

  Last year completion among starters was near-universal, so we expect this check to
  pass (no material gap in either direction).
- **Lee-bounds specification.** Lee (2009) requires a **monotonicity** assumption:
  we assume completion selection moves in one direction only — **anyone who would
  complete under arm A (the survey placed up front, the harder condition) would
  also complete under arm B** (equivalently, being in arm B never *reduces*
  completion). Under it — and **only in the supported direction** (arm B
  over-selected) — arm B's completers are the always-completers *plus* a marginal
  group present only because of the easier placement, so we **trim arm B** by the Lee
  proportion `q = (p_hi − p_lo) / p_hi`, removing `round(q·n)` responses. Trimming arm
  B's **top** tail yields the **lower** bound on the effect (post − pre) and its
  **bottom** tail the **upper** bound; arm A is left untrimmed. When completion is
  symmetric (the expected case) `q = 0`, nothing is trimmed, and the bounds collapse to
  the point estimate. We do **not** apply the mirror (trimming arm A) — the
  reverse-direction case is handled as a monotonicity violation above, not bounded.

### 5.6 Missing data

**In-app items (H1–H3): no item-level missingness by construction.** All three
evaluation items are **forced-response** — each is a required interface step and a
student cannot advance past it without answering — so among the completers who make
up every in-app contrast, each item is answered by definition. There is nothing to
impute or drop, and no item-level response-rate to report (it is 100% within the
analysis sample). The only missingness that arises is at the *unit* level — students
who never reach an item because they did not complete the module — which is a
completion issue, not item nonresponse, and is handled by the completers-only rule
and its attrition check (§5.5), not here.

Because item-level missingness among completers is *structurally impossible*, any
occurrence would be a **bug** (a wrong extraction key, a join drop, a persistence
failure) — **not** benign nonresponse. We therefore register a check + contingency
(paralleling §5.5's assumption → check → contingency shape) rather than an imputation
rule:

- **Detect.** A **data-integrity check** (the in-app analogue of the Sway pool check
  below) computes, per arm × item, the completer count vs the non-null-response count
  and surfaces any shortfall prominently in the report. In the expected case it reports
  a clean 100%.
- **Contingency (fixed analysis; qualitative reporting trigger).** The analysis is
  **invariant — complete-case, always.** The primary response to a flag is to treat it
  as the extraction/join error it almost certainly is: recover the value from source
  (forced-response guarantees it *was* collected) and re-run the *same* analysis on the
  corrected data. As a backstop, if a value is genuinely irrecoverable, we report the
  per-arm × item missingness rate and whether it is differential by arm; complete-case
  remains the analysis, and if the rate is **non-trivial or differential** we interpret
  the affected contrast within a stated limitation. No threshold is pinned: "non-trivial
  or differential" governs only that **publication caveat**, not which analysis runs — so
  unlike §5.5's completion threshold (which forks into Lee bounds) it is *not* an analysis
  fork and carries no confirmatory researcher degree of freedom. It is left qualitative
  by design.

**Sway items (H4/H5).** These arrive as Sway's de-identified aggregate pools; we
analyze the distributions exactly as returned. Sway's post-survey is
**forced-response**, and the data-sharing plan is a **biconditional**: Sway
marks a referred user `completed` **if and only if** that user's responses are
included in the returned aggregate pool (§5.4 / the Sway data-exchange format). So
each pool's *n* is *expected to equal* the completer count for that arm, and both
engagement items' pool *n*'s within an arm must match — there is no benign
item-level nonresponse to tolerate. We therefore run a **data-integrity check**
rather than a nonresponse caveat: per arm (mapping each completer's referral id to
its arm from our own records) we verify (completer count) = (pool *n*) for each
item, and (in-class pool *n*) = (out-of-class pool *n*). Any material discrepancy
cannot be real nonresponse under forced-response, so it is flagged as a **probable
export/join error** (a dropped record, a `user_ref` hashing mismatch, a partial
pool). A tolerance of **max(0.5%, 1 record)** absorbs an incidental small discrepancy while still catching a real fault.

**The check is a mechanized gate, not a footnote.** On a material discrepancy the
pipeline **suppresses the H4/H5 inferential outputs** (mirroring the ceiling rule —
descriptive distributions still reported) and surfaces the discrepancy prominently.
Because such a mismatch implicates our *whole* pipeline — the join key, the arm
metadata we send Sway at registration, the arm mapping — we investigate and correct the data. If a material discrepancy cannot be reconciled, **H4 and H5 are not conducted** — we report the discrepancy transparently and
descriptively, with no inferential test. This defaults to all of Sway, not
per-contrast: one material unexplained failure impugns the entire return.

### 5.7 Exploratory analyses

Anything not listed above is **exploratory and labeled as such** in output,
including but not limited to: subgroup breakdowns, the qualitative coding of the
free-text items, year-over-year satisfaction comparison, and any post-hoc test
prompted by the data. Exploratory results carry no confirmatory claim.

**Conditional demographic exploratory looks (main-effect only).** *Run iff the
Registrar demographics are approved for use (§4.4); otherwise not conducted.* Two planned
exploratory lines, both single-axis **main-effect group contrasts** (women / URM /
international / first-generation vs. their complements), reported with coverage and
the k = 10 small-cell suppression (§6):

- **Differential satisfaction ("recommend") by group** — the group contrast on the
  satisfaction item (both arms), a powered group-level difference with **no strong
  prior**, so exploratory rather than confirmatory.
- **Baseline differences on the other two constructs** — the same arm-A baseline
  group contrasts as §5.1b, but on **expected peer agreement** and **out-of-class
  seeking** (in-class comfort's baseline disparity is the *confirmatory* claim,
  §5.1b; these two are its exploratory companions — powered, but not priored).

**Moderation (`arm × group`) is deliberately omitted — a considered exclusion, not
an oversight.** We register **no** differential-treatment-effect analysis. At a fixed
enrollment N the interaction MDE (≈ 0.13 SD for a balanced split, rising to ≈ 0.19 SD
on skewed axes like international status) is far larger than both the plausible
differential (~0.05 SD) and the main-effect MDE (≈ 0.06 SD); additional cohorts
cannot rescue it (N is ~fixed per year — even pooling 3–4 cohorts only reaches
≈ 0.1 SD); and single-axis moderation is in any case blind to intersectional
disparities, while the full crossing that could catch them explodes into
hopeless cells. So moderation buys mostly over-interpretation risk; we accept that
subtle / intersectional moderation is out of scope and say so. This asymmetry —
differential **baselines** are powered and priored (→ confirmatory, §5.1b), while
differential **deltas** are underpowered and unpriored (→ omitted) — is the
organizing logic of the demographic layer.

---

## 6. Other

- **IRB / ethics status.** This program evaluation is conducted under a pending IRB
  exempt-status determination.
- **Generalizability caveat (Sway).** Sway-completers are self-selected,
  plausibly biased toward openness on exactly the measured constructs. Every
  Sway estimate is for the **Sway-completer population**, not the average TMB
  student — a generalizability limit, not an internal-validity one.
- **Sway is excluded from the demographic layer.** The demographic tiers (§5.1a,
  §5.1b, §5.7) apply to the in-app TMB data only; H4/H5 stay aggregate-only. Sway
  returns **de-identified aggregate pools**, so there is no individual to link to a
  Registrar record; doing so would require sharing student demographics with Sway or
  breaking the de-identified-pool constraint, and the Sway-completer N is too small for
  credible subgroups regardless.
- **Demographic linkage — privacy / IRB.** The Registrar linkage is **internal**
  (U-M records joined to U-M module data by campus id/email), conditional on
  data-steward + IRB release. Demographics are retained only in an
  **access-controlled analysis dataset**. Because the linkage is internal and adds no new data collection, it does
  not change the study's generalizability — it is a data-governance matter, resolved
  by the restricted-access posture below.
- **Completer estimand (TMB).** Post-module outcomes exist only for finishers, so
  the TMB effect is estimated among the ~80% who **complete** the module (both
  arms restricted to completers; §5.5) — not an intent-to-treat effect over all
  invitees, which is not identifiable here (non-completers have no
  post-measurement and non-starters have no pre-measurement). A generalizability limit, not an internal-validity one.
- **H4/H5 within-person retest (Sway).** Each Sway completer answers the two
  engagement items **twice** — post-module (baseline) and post-Sway — so an
  anchoring/consistency bias (answering to match one's earlier response) is possible.
  Two things bound it: the analysis is **unpaired** (§5.4), so no single respondent's
  two answers are differenced; and the two administrations are separated by the Sway
  chat, whose interval is **substantial and variable — hours to days** — which
  dissolves the working-memory echo a back-to-back retest would carry. The residual
  concern is therefore small, and the interval's multi-day, variable window is itself
  part of what the post-Sway measurement captures.
- **Post-treatment demand effect (arm B).** Arm B answers the evaluation items
  *immediately after* a module whose closing refrain ("Wolverines don't all think
  alike") nearly restates the H1 construct, so arm-B responses may partly reflect a
  demand characteristic rather than a belief change. This is a **construct-validity**
  limitation of the module-effect estimate (the between-arms design removes *within*-
  person retest demand, but not this post-treatment cueing); §1.3's framing is scoped
  accordingly.
- **History / maturation (Design 12).** Because arm B is measured *after* the module
  and arm A *before*, arm-B measurements fall systematically **later in calendar
  time**; any campus-wide event between an arm-A and an arm-B measurement is
  confounded with the arm (module) effect.  At the cohort's
  compressed onboarding window it is expected to be small and many students complete the module in one session, lasting about 45 minutes. However, the gap can not be eliminated by
  design.
- **Year-over-year note.** The satisfaction item's middle three response options were unlabeled in the 2025 version but labeled in the 2026 version (endpoints unchanged); top/bottom-box YoY comparisons
  remain valid, middle-of-scale comparisons should be treated cautiously.
- **Reproducibility.** All confirmatory analyses are implemented in frozen code
  at commit [`0634374`](https://github.com/presnick/tmb-eval/commit/06343749c1888b95327dace426f0212a6d3ccf90) (`tmb-eval`), tested against simulated fixtures spanning null, realistic-
  effect, ceiling, boundary, injected-baseline-disparity, and no-demographic-release
  scenarios. Every reported number traces to a documented query/computation.
- **Materials.** The survey instrument (item wording and response formats) is
  reproduced in §4.2. The frozen confirmatory analysis code and its
  simulated-data fixtures are posted to this OSF project alongside the
  registration (analysis code at commit [`0634374`](https://github.com/presnick/tmb-eval/commit/06343749c1888b95327dace426f0212a6d3ccf90), `tmb-eval`).

### Data availability & de-identification

The re-identification risk lives in the **published dataset**, not the analysis: a
row-level file carrying the demographic joint (the crossing we deliberately dropped
from *analysis*) would re-expose it as a disclosure surface, whose sparse corners
(international × minority × first-gen) are single-digit at N ≈ 8,000. Registered
posture — **one frozen codebase, published in full, run against two data
situations**:

1. **Open survey-response microdata** — the canonical `inapp-eval-1` object **with the
   `demographics` block omitted**: per row, the salted-hash `user_ref` (the salt is ours
   alone and is **never released**, so the hash is a pseudonym, not a quasi-identifier),
   `arm`, `started`, `completed`, the three evaluation items, and `satisfaction` —
   **with no demographic quasi-identifiers** — together with the `sway-return-1` object
   (the de-identified per-arm × item response pools plus the hash-keyed completion flags,
   which join to the in-app rows **only** by that withheld-salt hash). This is inherently
   low-risk and sufficient to **reproduce the primary ATE (H1–H5) exactly** — H1–H3 from
   the in-app object, H4/H5 from the Sway pools. The shared salted hash is the only
   cross-file key and, with the salt withheld, is not itself a quasi-identifier. (This
   open release is pending IRB approval.)
2. **Individual demographics and raw free-text are never released** in any form.
3. The **real Registrar-linked demographic dataset is restricted-access only**.
4. **Open synthetic demographic microdata + the frozen code** ship **regardless** of
   whether the RO data can be used, so the demographic pipeline is runnable and
   inspectable end-to-end; the synthetic data reproduce the *pipeline*, not the real
   numbers (which need restricted access). If the RO data can not be used, the
   demographic analyses are reported "not conducted," but the code is on the record.
5. Aggregate demographic results in the paper are published under a **k = 10**
   small-cell suppression standard — likely to be non-binding given the coarse single-axis groups, but stated.

So the open response microdata reproduces the primary **exactly**, while the open
synthetic demographic microdata reproduces the demographic **pipeline**; the real
demographic numbers are reproducible only via restricted access.
