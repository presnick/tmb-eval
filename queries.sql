-- 2026 evaluation — raw-response extraction feeding `inapp_exporter`.
--
-- POST-FREEZE DEVIATIONS: see docs/DEVIATIONS.md before trusting a completer count.
-- As of 2026-08-11 two participants were manually credited `completed_at` after a
-- persistence defect destroyed their responses, so `completed` below no longer
-- implies a populated payload — one of them has none at all. Completion is not a
-- sufficient eligibility test on its own.
-- As of 2026-12-11 both queries also exclude withdrawn invitees (`withdrawn_at`),
-- which removes pre-launch test accounts the admin/developer flags missed.
--
-- This is the ONLY SQL the analysis touches. It returns one row per **invited**
-- participant who at least started the module (has a `progress` row), in the raw-row
-- shape `inapp_exporter.export_inapp` consumes; the exporter then maps B1->B, drops
-- B2, coerces the stringified answers, normalizes + hashes the referral **email**
-- into `user_ref`, and emits sorted by that hash (never DB/id order). No arm mapping,
-- coercion, or de-identification happens here — the exporter owns all of it.
--
-- INVITEE RESTRICTION (FB-1): both queries `JOIN invitees i ON i.uniqname = u.uniqname`
-- (mirrors services/answerCounts.ts), so the analyzed population is exactly the invited
-- roster. Access is NOT roster-gated, so walk-in non-roster SSO completers otherwise
-- leak in; restricting here keeps the analyzed set uniformly counter-assigned (§2.4)
-- and correctly scopes §5.5's "completion among starters" to invited starters.
--
-- JOIN KEY (FB-7): `user_ref_raw` is the referral **email** — for invitees
-- email = uniqname@umich.edu deterministically. Sway returns completion data keyed by
-- the same raw email (whole file encrypted in transit); the exporter/adapter normalize
-- (trim+lowercase) and salted-hash it identically, so the two artifacts join by hash.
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
-- raw referral email before de-identification. Conditional on that release; absent, the
-- demographic tiers no-op and this query is unchanged.
--
-- H1 KEY: the H1 item key is `peer-agreement` and its value is a stringified 0-100
-- number. This is the shipped state (the sibling plan
-- plans/2026-07-03-awareness-to-percentage-item.md landed — renamed `awareness` ->
-- `peer-agreement`, switched storage from 1-5 Likert to 0-100; PRE-REG-UPDATES #6).

-- ============================================================================
-- inapp_export : the raw rows for inapp_exporter.export_inapp
-- ============================================================================
-- A participant is in exactly one arm (A or B1 here), so each item's value lives under
-- exactly one path. We select the arm-appropriate key by CASE on assignment_group
-- (deterministic — unlike COALESCE, a stray off-arm key can never win).
SELECT
  u.email                                                    AS user_ref_raw,   -- referral email (FB-7)
  u.assignment_group                                         AS assignment_group,
  TRUE                                                       AS started,        -- has a progress row
  (p.completed_at IS NOT NULL)                               AS completed,
  CASE u.assignment_group
    WHEN 'A' THEN p.answers ->> 'introduction/pre-survey/peer-agreement'
    ELSE          p.answers ->> 'conclusion/post-survey/peer-agreement'
  END                                                        AS peer_agreement_raw,
  CASE u.assignment_group
    WHEN 'A' THEN p.answers ->> 'introduction/pre-survey/in-class'
    ELSE          p.answers ->> 'conclusion/post-survey/in-class'
  END                                                        AS in_class_comfort_raw,
  CASE u.assignment_group
    WHEN 'A' THEN p.answers ->> 'introduction/pre-survey/out-of-class'
    ELSE          p.answers ->> 'conclusion/post-survey/out-of-class'
  END                                                        AS out_of_class_seeking_raw,
  p.answers ->> 'conclusion/post-survey/recommend'           AS recommend_raw    -- satisfaction 1-5, universal (both arms), §4.2
FROM users u
JOIN progress p ON p.user_id = u.id
JOIN invitees i ON i.uniqname = u.uniqname   -- invited roster only (FB-1)
WHERE u.assignment_group IN ('A', 'B1')   -- B2 is unassigned legacy (§2.4)
  AND u.is_admin     IS NOT TRUE          -- exclude staff (NULL-safe)
  AND u.is_developer IS NOT TRUE          -- exclude test/dev accounts (NULL-safe)
  AND i.withdrawn_at IS NULL;             -- off the roster (DEVIATIONS.md 2026-12-11b)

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
JOIN invitees i ON i.uniqname = u.uniqname   -- invited roster only (FB-1)
WHERE u.assignment_group IN ('A', 'B1')
  AND u.is_admin     IS NOT TRUE
  AND u.is_developer IS NOT TRUE
  AND i.withdrawn_at IS NULL              -- off the roster (DEVIATIONS.md 2026-12-11b)
GROUP BY 1
ORDER BY 1;
