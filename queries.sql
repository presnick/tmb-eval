-- 2026 evaluation — raw-response extraction feeding `inapp_exporter`.
--
-- This is the ONLY SQL the analysis touches. It returns one row per participant who
-- at least started the module (has a `progress` row), in the raw-row shape
-- `inapp_exporter.export_inapp` consumes; the exporter then maps B1->B, drops B2,
-- coerces the stringified answers, hashes the referral id into `user_ref`, and
-- emits sorted by that hash (never DB/id order). No arm mapping, coercion, or
-- de-identification happens here — the exporter owns all of it.
--
-- DEFERRED: per the plan, real-data wire-up runs after the cohort. This query is
-- written and frozen now against the known schema, but is not executed against real
-- data in this batch.
--
-- Answer keys (compound `{stage}/{blockId}/{stepId}`, confirmed in
-- modules/2026/src/screens/LikertBody.tsx:21-22 + the questionnaire slots in
-- content/stages-2026.ts). NOTE the block segment is `pre-survey` / `post-survey`,
-- NOT the generic `survey` the stages-2026.ts docstring mistakenly claims:
--   arm A:  introduction/pre-survey/{peer-agreement,in-class,out-of-class}
--   arm B:  conclusion/post-survey/{peer-agreement,in-class,out-of-class}
-- Satisfaction ("recommend", §4.2) is a UNIVERSAL post-completion step both arms
-- reach, keyed `conclusion/post-survey/recommend` regardless of arm
-- (content/stages-2026.ts:631) — so it is selected on that single key, not COALESCEd.
--
-- Administrative demographics (§4.4) are NOT in this DB. They arrive as a separate
-- IRB + data-steward-approved Registrar pull, keyed by campus id/email, and are
-- passed to `inapp_exporter.export_inapp(..., registrar=…)` which joins them on the
-- raw referral id before de-identification. Conditional on that release; absent, the
-- demographic tiers no-op and this query is unchanged.
--
-- H1 KEY DEPENDENCY: the H1 item key is `peer-agreement` and its value is a
-- stringified 0-100 number ONLY AFTER the sibling plan
-- plans/2026-07-03-awareness-to-percentage-item.md lands (it renames
-- `awareness` -> `peer-agreement` and switches storage from 1-5 Likert to 0-100).
-- Until then the item is `awareness` (1-5). This query targets the post-rename
-- state; confirm before running on real data (tracked in PRE-REG-UPDATES.md #6).

-- ============================================================================
-- inapp_export : the raw rows for inapp_exporter.export_inapp
-- ============================================================================
-- A participant is in exactly one arm, so each item's value lives under exactly
-- one of the two paths; COALESCE picks whichever arm's key is present.
SELECT
  COALESCE(u.uniqname, u.email)                              AS user_ref_raw,
  u.assignment_group                                         AS assignment_group,
  TRUE                                                       AS started,        -- has a progress row
  (p.completed_at IS NOT NULL)                               AS completed,
  COALESCE(
    p.answers ->> 'introduction/pre-survey/peer-agreement',
    p.answers ->> 'conclusion/post-survey/peer-agreement'
  )                                                          AS peer_agreement_raw,
  COALESCE(
    p.answers ->> 'introduction/pre-survey/in-class',
    p.answers ->> 'conclusion/post-survey/in-class'
  )                                                          AS in_class_comfort_raw,
  COALESCE(
    p.answers ->> 'introduction/pre-survey/out-of-class',
    p.answers ->> 'conclusion/post-survey/out-of-class'
  )                                                          AS out_of_class_seeking_raw,
  p.answers ->> 'conclusion/post-survey/recommend'           AS recommend_raw    -- satisfaction 1-5, universal (both arms), §4.2
FROM users u
JOIN progress p ON p.user_id = u.id
WHERE u.assignment_group IN ('A', 'B1')   -- B2 is unassigned legacy (§2.4)
  AND u.is_admin    = FALSE               -- exclude staff
  AND u.is_developer = FALSE;             -- exclude test/dev accounts

-- ============================================================================
-- starter_counts : QA aggregate for the completion-by-arm check
-- ============================================================================
-- Redundant with the row-level export above (the canonical inapp-eval-1 rows carry
-- started/completed, so attrition.completion_by_arm derives these itself). Provided
-- as a standalone sanity check when validating the export against the DB.
SELECT
  CASE u.assignment_group WHEN 'B1' THEN 'B' ELSE u.assignment_group END AS arm,
  COUNT(*)                                          AS n_starters,
  COUNT(*) FILTER (WHERE p.completed_at IS NOT NULL) AS n_completers
FROM users u
JOIN progress p ON p.user_id = u.id
WHERE u.assignment_group IN ('A', 'B1')
  AND u.is_admin     = FALSE
  AND u.is_developer = FALSE
GROUP BY 1
ORDER BY 1;
