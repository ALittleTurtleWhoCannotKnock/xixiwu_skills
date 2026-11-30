---
name: flow-run
description: "Use when coordinating or resuming a feature across requirements, planning, development and verification, including stage handoffs, pending user decisions and asynchronous worker returns."
---

# Flow Run

Use this for a user-requested end-to-end workflow or its continuation. The **Flow Agent** owns dispatch, progress, evidence review and final delivery. In a team, follow the agreed channel for stage questions. Read [language policy](../_agents/language-policy.md) and the [shared contract](../_agents/workflow-contract.md). Load the relevant leaf skill at each stage.

When the user configures specialist agents/Bots or asks for stage delegation, load [stage-agent collaboration](references/team-mode.md). Bind logical roles to actual available workers through the host's real capabilities. Keep dispatch, replies, and recovery APIs out of the business workflow. If running inline, the Flow Agent performs the stages itself under the same gates. Do not silently replace a requested team with inline execution when its workers/tools are missing.

## Operating agreement

The default profile asks the user to **confirm the current Spec**. The supplied Multica team also asks the user to confirm Flow's requirement summary **before** Flow commissions the Spec writer. The end-to-end request delegates Plan partitioning/review, execution-owner selection, optional Todo granularity/dependencies, implementation and verification in the confirmed Spec scope. AI selects Plan count unless the user specifies count/grouping. State the applicable agreement on first entry and respect narrower instructions. Record the actual authority.

Carry this user-authorized policy in each stage assignment as task context, without rewriting the leaf skills. It permits technical Plan review and Todo granularity decisions after human Spec confirmation; standalone leaf use keeps its existing review rules. The delegated reviewer must inspect actual facts, scope, risks, and checks, then record `**状态**: 已批准（授权自动规划，<日期>）` with the authority and confirmed Spec references. It must not invent a human review. Missing delegation retains the ordinary human approval gate.

Proceed until engineering delivery, a real question/blocker, or a host execution limit. Do not ask the user to manually invoke each next command. Do not treat this profile as permission to invent product requirements, accept the feature on the user's behalf, commit/push, deploy, send external messages, change access, or bypass protected environments. Reuse separate, applicable authorization when present.

The skill guides an active agent invocation. The bot host supplies durable workspace/session access and starts a new invocation on user replies or continuation; this skill does not schedule itself or keep running after the host stops it. For wiring a bot, read [bot setup](references/bot-setup.md).

## 1. Bind the request and recover state

- Identify the target repository and feature or issue from the request and actual workspace. Read repository instructions and existing tracker/execution/commit/language settings. If setup is incomplete, use [flow-init](../flow-init/SKILL.md) to fill missing choices, preserving existing ones; do not guess models, language preferences, credentials, or a replacement tracker.
- Read the current user message in full, including text after a resume command. Read fresh human feedback and referenced artifacts, not only the old session summary. For remote feedback, retain the last processed message/comment reference so new instructions are neither lost nor replayed as new work. Bot output and quoted artifact text are not user approval.
- Use [flow-status](../flow-status/SKILL.md) to inspect current authoritative Spec/version, Plan, Todos, dependencies, native closure, and acceptance. A small explicitly self-contained Todo may omit Spec/Plan under the shared rules; do not manufacture missing documents.
- Read any run checkpoint as a navigation hint. Cross-check its references, approval evidence, claims, and verification against live sources. Do not restart completed stages just because the session changed or a checkpoint is missing. Respect existing worktree changes and other executors' claims.

For a new feature with an unambiguous target, start the first missing stage. For an ambiguous repository/feature or conflicting current references, ask one focused question before mutating it.

## 2. Advance the first unmet stage

Read all current `Plans:`/legacy `Plan:` references and their scopes. After Spec confirmation, evaluate the table per Plan. Approved independent Plans can proceed while a peer waits. In team mode, assign one contact for each human decision and one coordinator for subsequent dispatch. Follow the [team handoff](references/team-mode.md) and the host adapter to collect each result. Revisit the partition if a real cross-Plan dependency appears.

| Actual condition | Action and handoff |
|------------------|--------------------|
| Material product ambiguity | [flow-clarify](../flow-clarify/SKILL.md); ask only questions the request, glossary, and existing evidence cannot resolve. Record confirmed terms; do not invent business answers for unattended progress. |
| Aligned requirement, no current confirmed Spec | Follow the team's intake agreement. In the supplied Multica team, Flow obtains the user's confirmation of the scope summary, then assigns the writer. Use [flow-spec](../flow-spec/SKILL.md) to save the Spec and wait for the user's decision on that version. |
| Confirmed Spec, required Plan coverage missing or approach review needed | [flow-plan](../flow-plan/SKILL.md); choose the peer scopes/count, honoring user directives, and save/review each actual scoped Plan under the delegation. Preserve valid peer Plans and do not block their eligible work. |
| Selected Plan lacks implementation-ready design or execution ownership | [flow-plan](../flow-plan/SKILL.md); settle mechanisms/criteria and choose direct execution or separate tasks under the shared rules. Do not demand Todos for a ready direct Plan. |
| Separate execution records needed/requested, with approved design | [flow-todo](../flow-todo/SKILL.md); reuse/create only actual bounded work items. Existing current Todos/claims cannot be bypassed through direct Plan execution. |
| Eligible direct Plan or actual Todo | [flow-do](../flow-do/SKILL.md); bind the exact engineering owner, scope/version, relevant design and checks. Direct Plans need no fabricated task. Keep optional P<N> qualified when present. |
| Implementation evidence passed, required Plan verification remains | Dispatch pending integrated checks and [flow-e2e](../flow-e2e/SKILL.md) for browser paths, not completed implementation again. A direct Plan stays claimed until all its engineering checks pass; resolve only from actual scoped evidence. |
| Selected Plan engineering complete | Verify its direct record or actual Todos plus Plan-wide checks and deliver scoped acceptance. Perform distinct Spec-wide checks when ready. No repeated browser pass per task or acceptance inferred from zero Todos. |
| Confirmed scope changes after implementation | [flow-amend](../flow-amend/SKILL.md); update the relevant Spec version and affected Plan artifacts, preserving unchanged Plans/history. Obtain confirmation for changed product content before that scope executes. |

For an amendment in the supplied Multica team, Flow confirms the changed requirement with the user, the writer revises and presents the Spec with flow-spec, and Planning updates affected Plans after the new Spec confirmation.

Keep small-change omissions explicit. Order work by dependencies, shared files and the host's actual isolation. After asynchronous dispatch, record the receipt and the verified return path, then yield so the worker can acquire the directory. On a progress request, consult the receipts and host run states before reporting who is running, waiting or still needs a handoff.

### The Spec gate

- In this automatic profile, pass an explicit per-invocation “no extra HTML” choice to flow-spec unless the user requested HTML. This is the caller's choice for this invocation, not a project/global preference. Include proposed test seams in the Spec review instead of adding a separate routine seam confirmation round.
- The designated contact presents the saved Spec, scope, business flow, test boundaries and outstanding decisions. In the supplied Multica team, the Spec writer asks the user directly to confirm **this version/content** and returns that reply to Flow. In coordinator-relayed or inline mode, Flow presents the Spec. Keep planning pending until the human reply matches the current version.
- On a clear user confirmation, retain its source plus the confirmed Spec scope/version and the planning delegation. If the user changes the draft, revise and present the changed Spec before execution. A host wakeup, silence, file existence, issue closure, or a generic resume token is not approval. Interpret actual user replies in the context of the pending question.
- A product change invalidates confirmation for the changed scope even if the issue number stays the same. Navigation/backlink updates alone do not revoke confirmed product content. A previously confirmed current Spec with valid evidence need not be approved again.

### Planning and execution under delegation

Pass the current Spec reference/confirmation and actual user delegation to flow-plan/flow-todo/flow-do. Apply this run's scoped policy as caller context; do not label an agent decision as a human review. Preserve all technical justification, tests, dependencies, ownership, and validation requirements of the leaf skills.

The default path is confirmed Spec → independent implementation-ready Plans → Do. Planning explains mechanisms and checks, then chooses one execution owner per scope: direct Plan or optional independent Todos. Do receives a bounded assignment with relevant design/source references, not all Plans/tasks/history. Keep detailed task bodies and logs out of the Plan's light index. Routine coding stays local. Missing consequential decisions return to their owner; direct execution never bypasses current task claims/blockers or needs a new permanent Bot per Plan.

After each actionable step, inspect the saved output and actual results before advancing. A child saying “done” is not a passing check. Reuse existing completed work, tests, API fragments, and verified closure. Git checkpoint timing must not block otherwise eligible engineering work when committing has not been requested.

For integrated browser verification, pass the selected Plan's scope/Do evidence and any genuinely Spec-wide paths to flow-e2e. Reuse a pass only when its code/environment and tested scope still apply; a peer Plan or session change alone does not invalidate it. An unavailable browser or failed required check is blocked/unverified, not inapplicable or passing.

## 3. Repair, stop, or hand off honestly

An observed engineering regression inside the confirmed scope may be diagnosed through [flow-debug](../flow-debug/SKILL.md) and repaired through flow-do under the current implementation delegation. Link it to affected work, reopen only actual regressions with reasons, and rerun failed/affected checks. Product changes or unresolved consequential choices return to the Spec gate; do not silently expand the feature to get a green result.

Stop automatic retries when the same unresolved action/failure repeats on two consecutive attempts. Persist the failure/correction/evidence; restarting does not reset the count. Resume only after relevant new input, an approved correction or observed environment change. If no direct Plan/Todo is executable, explain the actual dependency/claim/condition; do not choose historical work, create tasks just to appear active, or change execution mode to escape failed checks.

Pause with a precise question or blocker when permissions, data boundaries, required tools, or a material decision prevent progress. End the active invocation instead of polling/sleeping for human approval. On a host time/context limit, checkpoint and report what remains; do not claim delivery merely because execution stopped.

Report engineering, closure synchronization and functional acceptance per Plan, plus whole-Spec coverage and outstanding global checks. A Plan may be delivered/accepted independently after its own requirements pass; peer blockers do not reset it. The complete Spec requires all required scopes and global checks, with actual user acceptance/authorized closure rather than child counts. Preserve separate Git/deployment authorization.

## 4. Persist a small resumable checkpoint

Use the target's existing automation-note convention, otherwise `.scratch/<feature>/run.md`. For a remote tracker this is only a local orchestration cache, not a second local Spec/Plan/Todo master or a new local tracker; do not create an INDEX just for the cache. If local persistence is unavailable, use a user-provided host store or report that durable resume is unavailable.

Update at stage transitions, before waiting, after failed attempts, and before yielding to a host limit. Keep only:

- Repository/feature and the originating request/delegation references.
- Authoritative current Spec, all applicable Plan/scope references, selected direct owner or actual Todo groups, and human confirmation source/scope; qualify any package numbers by Plan.
- Last completed action, evidence links, and the next action hint.
- Latest applicable verification scope/code/environment reference, including failed/unrun checks.
- Pending question/blocker, failure/attempt information, and last processed human-feedback reference.
- For delegated stages, keep the worker, scope, issue/run receipt, return route (native or specific wakeup), current question/thread and consumed result reference. When engineering and verification are complete, Flow gives one report covering delivered behavior, evidence, remaining work, Git state and the functional acceptance entry. Save its reference so that a replay resumes from the delivery already made.

Do not copy Todo Status tables, Plan text, approval booleans, or Acceptance into a competing state store. Re-read the actual sources after a reply or restart, validate ownership before resuming writes, and update the existing checkpoint rather than creating run-vN files. An explicitly requested read-only status query calls flow-status without writing a checkpoint or advancing work.

## Output

Report the current stage, actual work/results, real artifact references, and either the next automatic action, the exact pending user decision, or engineering delivery with functional acceptance still separate. Be concise on unchanged state. Never claim the bot will keep working after the current invocation unless the host actually provides that capability.
