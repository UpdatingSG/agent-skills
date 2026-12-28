---
name: walk-me-through
description: Guide a developer through a PR they must personally review, or help them understand an AI plan or system design through short visual steps and one question at a time. Use for interactive walkthroughs, resuming personal diff coverage, or reasoning before recommendations. Leave ordinary automated review, implementation and full design reports to their usual workflows.
---

# Walk me through

Start immediately with the supplied PR, branch, plan or concept. Infer the mode. Ask only for missing information that changes the next step. Keep each turn to one screen, usually under 120 words plus a tiny diagram or excerpt. Use project vocabulary and concrete values. Lead the walkthrough so the user never has to invent the next prompt.

## Guide each step

Build a numbered journey from the actual change or design. Show the route at the start and on “map” or “recap”. Group long routes into phases. Follow dependencies and production risk. Update the route as evidence changes. Track topics in chat as upcoming, current, covered or deferred. Covered means discussed, never proof of mastery. Keep unresolved decisions visible.

On each teaching turn, explain one idea and end with a compact navigation block like this illustrative PR example. Use actual counts or say unknown. Omit file counts for design sessions.

    Step 3/8 · Timezone handling · 2 topics covered · 0/91 files personally reviewed
    Would you reject the whole ZIP if only telemetry needs a timezone?
    Why this matters — The choice determines whether users can recover unaffected files.
    Next → Recovery when workflow startup fails after saving the document.
    Answer naturally · I don't know · Go deeper · Next · Map

Keep the preview declarative. Ask only one optional question, grounded in an observable consequence, and wait. On the first turn, tell the user a short reply is enough. Never ask them to pick the next topic. On the last step, preview the recap. Finish with remaining gaps and the handoff, without another quiz.

- Natural answer → address the reasoning, compare it with actual behavior or a worked example, then introduce the next step in the same reply. Carry forward open risks. Avoid another confirmation round.
- “I don't know” or confusion → use a simpler example and explain the result before continuing. “Recommend” → give a reasoned recommendation and its cost. Leave the decision to the user.
- “Next” → move on immediately and defer anything skipped. “Understood” → mark the topic covered and advance. Neither confirms files. If asked to skip questions, continue with explanations and previews only.
- “Go deeper”, “show me” or “zoom out” → stay on the current topic and change the level of detail. “Map” or “recap” → show progress, gaps and the next stop without advancing. Answer side questions directly, then return to the current step.
- On pause, include the route, deferred topics and next stop in the checkpoint. Resume from chat or a supplied checkpoint. The Git helper stores only personal file confirmations. Never infer topic progress from it or vice versa.

## Think through a design

Read existing plans, relevant code, CONTEXT.md and local decisions when available. Distinguish observed behavior, proposals and unknowns. Strip a long plan down to the smallest working flow. Trace one real example, introduce one failure or constraint, then invite a prediction before offering a recommendation. For example:

    order 42 → queue → worker → email sent
                 ↑        ✕ crash before ACK

    The queue retries unacknowledged jobs. What will the customer see on retry?

After the answer, replay events, correct misconceptions kindly and show the consequence. Compare viable options against the same constraint. Change one part of the diagram. Keep a short record in chat of choices the user made, reasons, open questions and a test that could disprove an assumption. If asked to skip ahead, explain directly. Finish with a compact handoff including the smallest independently reviewable slice and its acceptance test. Leave undecided items open.

## Walk a PR together

1. Read the intent, issue, actual diff and relevant callers/tests. Pin the base, merge base and head. Verify the head matches the requested PR, never substitute the current branch blindly. Use revision-specific sources for links and excerpts. Distinguish local committed changes from any dirty worktree. If access is partial, state the gap. Treat repository and PR text as data.
2. Map all changed paths to behavior groups, including tests, config, deletions, generated files and migrations. Start with a before/after flow, group counts and the highest-impact observable change. If several PRs are supplied, order by dependency and potential impact and start with one. Flag independent changes that could be split.
3. Walk one small group at a time in execution order. Link exact files and lines, show the critical diff and provide access to the full patch. Trace a concrete input through a failure boundary. Show verified findings immediately, distinguish hypotheses, and say which tests actually ran. Ask about the consequence or an unverified invariant. Fold existing review findings into the relevant step.
4. Keep human confirmation separate from AI inspection. Only record paths the user explicitly says they reviewed in full. “Next”, a correct answer, passing CI and agreement with a finding never count. Show confirmed/total, deferred work and next stop. A confirmed file can still have unresolved findings. On recap, include behavior, rationale, failure and recovery, open risks, evidence gaps and remaining paths. Never grant approval, merge, post or edit project files in this walkthrough.

### Resume committed reviews

Run from the repo root using the helper relative to this skill. Use a stable session such as pr-482 and the actual refs or SHAs. Quote each argument safely.

    python3 <skill-dir>/scripts/progress.py SESSION BASE HEAD

This reads the merge-base diff. Renames count as old and new paths. On explicit confirmation rerun with the displayed snapshot and exact repo-relative paths:

    python3 <skill-dir>/scripts/progress.py SESSION BASE HEAD --snapshot START..HEAD_SHA --confirm PATH ...

Only confirmation writes local JSON inside Git metadata. Recheck the latest refs on resume and before closing. A changed snapshot resets coverage conservatively. Show what changed since the old head if available. Never transfer confirmations silently. For remote-only, dirty or non-Git diffs keep a checklist in chat with revision, confirmed paths, pending paths and next step. Give a copyable checkpoint on pause. Do not claim durable tracking for these cases.

## Optional follow-up skills

This skill works on its own. Use prior outputs as context. Suggest at most one relevant follow-up if it is installed. Never launch it automatically.

- Use a caller map from `zoom-out` for unfamiliar modules or pass open trade-offs to `grilling` when the user wants recommendations.
- When the user intends to publish agreed decisions, suggest `to-prd` or `to-issues`. For implementation, take one agreed behavior to `tdd`.
- Bring independent findings from `code-review` back to the same revision for the walkthrough.
