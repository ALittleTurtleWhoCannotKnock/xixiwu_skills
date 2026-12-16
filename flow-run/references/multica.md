# Multica adapter

Source baseline: [multica-ai/multica](https://github.com/multica-ai/multica), revision `3c5c8b245359b9b8e913a47f97211f2a3426f149`. This is optional host guidance; logical roles and stage methods remain host-neutral.

## Install methods and bind identity separately

Use the self-contained `dev-flow.skill` distribution with `multica skill import --file`, then add its returned skill ID to the actual agent. A local `npx skills add` or CLI skill symlink is not a Multica workspace import. Workspace packages are snapshots; source updates do not refresh archive imports automatically.

The display description does not enter the execution prompt. Put the selected role in the agent's persistent **Instructions** field. The repository's Multica install target imports one package, adds that binding without deleting other skills, and maintains a marked role-instructions block while preserving custom instructions outside it. Review old custom rules for contradictions; never claim the package alone reconfigured the agent.

The supplied `flow` profile owns user intake and coordination. The `requirements` profile is the Spec writer and uses flow-spec as its sole stage method. Planning, Development and Verification own their respective engineering stages. Agent Access controls invocations. Filesystem and command permissions depend on the runtime. See the [configuration guide](https://github.com/multica-ai/multica/blob/3c5c8b245359b9b8e913a47f97211f2a3426f149/apps/docs/content/docs/agents-create.zh.mdx) and [security model](https://github.com/multica-ai/multica/blob/3c5c8b245359b9b8e913a47f97211f2a3426f149/apps/docs/content/docs/security-model.zh.mdx).

If the team also exposes individual stage skills in Multica, attach flow-clarify to Flow alongside flow-run and flow-status. Keep flow-spec as the writer's only individual stage skill. Both roles use the shared dev-flow package for the current instructions and resources.

## Requirements intake and Spec handoff

Bind the Squad ID, Flow leader and Spec writer in the team's private instructions. Start new requirements with Flow, either directly or on the squad-owned feature issue. If the conversation starts in private Chat, share the agreed summary and its confirmation with the writer through an authorized project record.

1. Flow uses flow-clarify with the user and presents a short scope summary. An answer to one question leaves the rest of the discussion open. Once the user explicitly agrees to the complete requirement, Flow sends that summary and its confirmation source to the bound Spec writer through one stage assignment. This decision authorizes drafting only. Preserve the parent assignee and record the actual dispatch receipt.
2. The writer uses flow-spec, registers the [pending revision](../../_agents/workflow-contract.md#spec-review) and gives the user the saved link, revision and validation boundaries in the stage discussion. Handle wording corrections there and show the revised version. If the requested behavior changes the agreed scope, return it to Flow to clarify the delta with the user before revising. A draft-ready result or a completed worker run leaves the issue waiting for review.
3. After the user explicitly confirms the current saved Spec, the writer records the reply and returns that version and source to Flow once on the [configured return path](#collect-the-worker-result). If the user's reply starts a new worker run on an individual issue, use that run's receipt or a single authorized return addressed to Flow. Reuse an existing receipt, including a queued leader. Flow verifies the reply against the saved revision, checks that the designated writer promoted it, and dispatches the first eligible Planning assignment once under the existing authority.

Flow owns overall progress and sends the final report. Later specialist questions stay in the assigned discussion, with one contact per decision. [Multica routes replies by discussion context](https://multica.ai/docs/mentioning-agents#automatic-routing-of-replies).

## Use the actual host dispatch and return contract

For a five-role squad, use the [Chinese squad policy template](../assets/multica-squad.instructions.zh-CN.md). Replace its five role placeholders with actual, verified workspace members and select the Flow Agent as leader. Create only the intended squad, add the four specialists with descriptive roster roles, save the rendered instructions, and read back leader/membership/instructions before assigning work. The leader normally becomes a member automatically; verify this rather than adding duplicates. The template configures routing and confirmation policy, not tool permissions or scheduled execution.

Read Multica's injected runtime brief and actual CLI help. During a managed run, use the executable supplied in `MULTICA_CLI_PATH` as instructed by that brief rather than choosing a possibly older CLI from PATH. Use the current project/workspace and actual agent/squad IDs; do not apply PI-Bot's message_bot or ask_user APIs here.

For persistent multi-agent issue workflows, a configured Multica Squad supplies a native coordinator path: designate the Flow agent as leader and bind the specialists as members. The leader delegates with the exact mention links provided by the squad roster, records its squad activity, and follows the host's re-triggering protocol when members report. Plain `@name` text is not sufficient. Do not create a squad, change Access, or add members merely because the method library is installed; ask for missing bindings or use an already authorized team.

Choose one dispatch trigger per unit of work, either a roster mention on the parent or assignment of a child. Match the resulting worker run to the dispatch comment/assignment, worker, workspace and issue. Persist the actual run ID. Check the injected task identity before relying on Squad behavior. A coordinator working on a personally assigned issue may need the individual-issue return route below.

### Collect the worker result

First inspect the exact worker run. **If it has already ended and Flow is handling it now, process it in this turn.** Record its result or missing checks, the consumed run ID and the next disposition. This also recovers an interrupted dispatch. Skip creating a wakeup for that known terminal run, including failed, cancelled or progress-only results. Apply the return routes below while the worker is still in flight.

- **Native Squad.** On a squad-owned parent, the member posts its result or blocker under the original delegation. For a comment-triggered run, reply with the actual trigger comment as `--parent` when using the CLI. Flow can also use the native completion event for the relevant children/stage. A child-only comment needs a verified route back to the parent. Identify the failure return too. Include links to evidence stored on another tracker. Use one verified route per result.
- **Individual issue.** When the parent must keep its individual assignee and a same-issue worker has no native return to Flow, bind a one-shot rule to that worker's exact run. First inspect the checkpoint, `issue runs` and `issue wakeup list`. Reuse a matching rule, a delivered result or a queued coordinator handling this receipt. Otherwise register once as Flow on the issue where the worker actually runs. From a parent, use a native child/stage return or a supported linked-issue condition for work on a child. Task events belong to their own issue.

For a live same-issue receipt, set the four variables below from the actual issue, worker run, Flow agent and a wait window appropriate to the task. This example uses CLI 0.8.2.

```bash
"$MULTICA_CLI_PATH" issue wakeup create "$ISSUE_ID" \
  --event task.completed,task.failed,task.cancelled --task-id "$WORKER_RUN_ID" \
  --agent-id "$FLOW_AGENT_ID" --mode once --expires-in "$WAIT_WINDOW" \
  --on-timeout wake --instruction "Review worker run $WORKER_RUN_ID on $ISSUE_ID against the assigned checks. Continue from the evidence or report the blocker."
```

Read back the rule ID, issue, worker run, target and terminal events. The worker returns evidence through the assigned record. The rule supplies the leader trigger. Registration covers a worker that ends between the active-run read and the write. A fired one-shot may already be disabled. Inspect its receipt and resulting run before considering a new registration. On an ambiguous write or a permission error, re-read the records and report any missing return path with the worker receipt. On expiry or a native retry, identify the actual in-flight run and its return path before arranging any further wait. [Issue wakeups](https://multica.ai/docs/issue-wakeups) · [CLI implementation](https://github.com/multica-ai/multica/blob/b7f8efcaa/server/cmd/multica/cmd_issue_wakeup.go)

End the dispatch turn once the return is arranged. Under `in_place`, even a coordinator waiting for a worker can hold the directory that worker needs. `waiting_local_directory` means a run already exists. Report its queue state and holder if known. A member result with no corresponding leader receipt, pending rule or run calls for handoff recovery. On a callback or timeout, check the worker's real state and scoped evidence: an active or queued run keeps its assignment, complete evidence advances once, and a progress sentence, failure or cancellation needs reconciliation. Read-only status queries only report these facts.

Generic background tool handles have a different lifetime: Multica's ordinary top-level run ends when its turn exits and does not provide a background-completion wakeup. Do not launch run-owned work in the background and yield while claiming its result will resume you. Use a supported foreground call that actually collects results, or an explicitly configured persistent issue wakeup/native Squad mechanism. Follow host-required recovery and activity/status rules; a generic skill cannot waive them.

These behaviors are described in the [Squad guide](https://github.com/multica-ai/multica/blob/3c5c8b245359b9b8e913a47f97211f2a3426f149/apps/docs/content/docs/squads.mdx) and [runtime brief](https://github.com/multica-ai/multica/blob/3c5c8b245359b9b8e913a47f97211f2a3426f149/server/internal/daemon/execenv/runtime_config_sections.go). Inspect actual artifacts and check results regardless of task/issue completion messages. A private capability-introduction chat is not evidence that a Squad or tool restriction is configured.

## Todo groups and execution contexts

Apply the [generic rules](team-mode.md) to Spec → independent implementation-ready Plans → Do, with optional Todos for separately tracked work. Honor user Plan count/grouping and bind each native execution task to its actual direct Plan or Todo owner/Scope/version. Keep the declared tracker authoritative: GitHub-owned design/task bodies are not copied into Multica. Existing task claims/dependencies cannot be bypassed through direct parent execution; independent approved peers remain eligible.

A direct Plan's engineering Status stays claimed while required integration/browser checks remain, then resolved only on complete scoped evidence. Its Plan acceptance issue remains open/review-pending for the user; do not apply engineering Todo auto-close to it or report resolved/open as a sync failure. Native host job completion is separate. The Plan contains design plus a compact current record or light task index, not full task/test/log copies; dispatch only relevant design and verifiable references.

Small related Todos within a Plan may share a session/checks; independent groups/Plans may use distinct native tasks and isolated contexts. Reuse existing agent roles/configuration rather than making one Bot per Plan. Several peer Plans are not serial workflow stages: do not introduce stage barriers that make one new Plan depend on another. A coordinator merges the full Plan registry from returned scoped references; separate writers must not overwrite it with only their own Plan.

Use only the host's actual child-task/session capabilities. Assigned executable child issues already trigger their agent; do not also mention it on the parent for the same work. Park dependent work until its declared prerequisites hold. Pass each worker only its bounded scope, actual authority and relevant references. Completion, actionable questions/blockers and host limits need a return; routine progress and already-consumed results need no additional public acknowledgement loop beyond required host logging.

The CLI and [project-resource guide](https://multica.ai/docs/project-resources) distinguish `in_place` (same-directory runs serialize) from isolated `worktree` execution. Agent concurrency limits alone do not remove directory locks. Worktree delivery creates local Git commits; verify the runtime's capability and compatibility with the project's commit authorization before changing resource modes. Preserve existing resources, models and permissions; do not switch modes merely because a group could be parallel. Inspect the groups' actual code and required checks before integrated verification, regardless of native run/issue completion.

## Optional workflow for the five-role squad

Workflow guidance was checked against Multica revision `61e7e8f966f53478f3efe68ec50c5a5fdd00a51f` and CLI 0.8.0. The server [rejects squad and creator step handlers](https://github.com/multica-ai/multica/blob/61e7e8f966f53478f3efe68ec50c5a5fdd00a51f/server/internal/issueworkflow/issueworkflow.go), although some CLI help and type declarations still list them. A squad-owned parent stays with the Squad through intake and Spec review. Its No handoff columns show progress while its leader coordinates specialists.

Create a separate named workflow from [the step template](../assets/multica-workflow.steps.json). Its five product-stage columns are 需求与规格 → Spec 待确认 → 方案与待办 → 开发实现 → 集成验测, followed by in_review for functional acceptance. All seven built-in statuses remain available for engineering Todos, blockers and existing issues. The engineering path is todo → in_progress → done after implementation, required checks and review, while the feature parent stops at in_review for functional acceptance. Explicit next-status references keep engineering Todos out of the feature-stage chain. New status names belong to the workspace's shared status library; do not rename existing shared statuses to customize one project's board.

After creation, read back the workflow and resolve the actual generated status keys. Render [the Chinese squad workflow instructions](../assets/multica-workflow.instructions.zh-CN.md) with its name, ID and verified stage-key mapping, back up the squad's existing instructions, and maintain one separate `dev-flow-workflow` marked block. Preserve other instructions and squad settings. These instructions keep Spec confirmation, parent acceptance and engineering Todo closure distinct; workflow columns alone do not enforce those decisions.

Create only the requested workflow. Switch a project only when its target is authorized, first using `multica project workflow set <project-id> <workflow-id> --dry-run`; inspect status mappings and verify the saved project workflow afterward. Creating the workflow and switching a project do not prove actual dispatch, confirmation or verification works. A No handoff column keeps the assignee and starts no run: after moving between active stages, the leader continues the next dispatch in the current turn rather than waiting for a nonexistent automatic wakeup. See the [official workflow guide](https://multica.ai/docs/workflows).

## Environment boundary

Role instructions constrain intended behavior; they do not remove coding tools from the underlying harness. Multica's documented default runtime grants the daemon user's filesystem privileges and does not promise a filesystem sandbox. If a deployment needs a coordinator that cannot write application code even if instructions are ignored, arrange an actual host/runtime/OS boundary and verify it independently. Do not describe prompt compliance, disabled Skill discovery, or Access settings as that boundary.

This repository does not silently change sandbox, approval, model, token, MCP or OS settings. Source review, archive validation and simulated CLI tests do not prove a live workspace's enforcement or end-to-end Squad operation.
