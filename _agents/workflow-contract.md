# Shared Workflow Contract

Workflow skills and the implementer share these field formats/default semantics. The target repository's `docs/agents/issue-tracker.md` declares its actual state vocabulary.

Resolve interaction/artifact preferences from the target repository's language.md using the supervisor-supplied or adapter-appended policy (`_agents/language-policy.md`). Ordinary work may use a temporary fallback for missing preferences, without saving inferred defaults.

<a name="spec-review"></a>
## Decisions and Spec review

| Decision | Evidence and owner | What it enables |
|---|---|---|
| Requirement agreement | User reply to the complete scope summary in the intake discussion, where required | Drafting the Spec |
| Spec review | User reply to the saved product revision, scope and validation boundaries, referenced from that Spec | Planning the confirmed scope |
| Technical approval | Plan `**状态**` and evidence of user approval or authorized technical review | Preparing direct execution or separate Todos |
| Engineering completion | Direct Plan or Todo `Status` and required check, review and artifact evidence | Engineering delivery of that scope |
| Functional acceptance | `Acceptance` and the user's actual functional verdict at the owning Plan or Spec | Acceptance of the verified scope |

None grants Git or deployment permission. Preserve the explicit small-change omissions below.

1. Give a new draft a stable revision within its Spec version, e.g. `Revision: v2-r1` or a tracker revision. Write `Spec review: pending`. On product edits or changed validation boundaries, retain previous evidence as history, advance the revision and present the new content. Backlinks, review stamps and navigation alone leave the revision intact.
2. Register the draft as **pending** on save. Locally use `**待审规格**: [v2](spec-v2.md)` in INDEX. Keep `**当前版本**` on the effective Spec, or `none` before first confirmation. Remotely use the declared version convention, keeping the effective content retrievable even in a shared issue. Reuse the candidate on retry. Never overwrite the only confirmed copy or select by highest filename.
3. In the review request retain a stable reference to the content presented (tracker revision, snapshot or a verifiable record of the rules and checks). Before promotion reread that content, the actual user reply, current source and registry. Resolve any conflict or material open question first. Record e.g. `Spec review: confirmed (v2-r1, <reply reference>, <scope>)` on the Spec and retain the real evidence. A plain stamp, summary approval, generic resume, silence, older reply or host completion is insufficient. If the content changed under the same label, present it with a fresh revision. For local-only replies keep a dated attributable excerpt tied to the reviewed content if no durable link exists.
4. Promote only the matching confirmed revision, remove its pending pointer, and preserve prior history and peer references. Reconcile interrupted writes by fresh reads. A pending change holds only affected work. Never execute changed scope from the prior approval. Recheck the affected Plan before execution. A partial reply leaves uncovered decisions pending.
5. Read legacy records by actual content and matching confirmation evidence, including existing discussion records. Missing proof is unknown. Request only the missing decision before dependent work. Preserve verified prior progress and avoid rewriting historical artifacts.

<a name="执行任务与Todo"></a>
## Prepare bounded execution before dispatch

The default path is **Spec → one or more independent Plans → Do**. A Plan owns an independently deliverable scope and enough technical design to start development. Create separate Todos when independent ownership, dependencies, recovery, host tracking or the user's request requires them. A Todo owns one bounded engineering result; it need not span every layer. Ordinary coding steps stay local; no extra task-document layer is required.

Before dispatch, the planning owner or stage supervisor prepares enough detail for the executor to identify:
- the concrete result it must produce and the exact Plan or Todo scope it covers;
- the available inputs, settled rules, prerequisites and relevant current code/Plan references;
- the permitted change boundary and what remains outside this task;
- the checks or examples that establish this task's completion.

The executor still chooses routine local coding details. It should not receive an undivided feature goal that requires it to clarify product policy, choose the architecture, decompose the work and implement everything in the same assignment. If an unknown can change the task's inputs, approach or scope, first assign a focused investigation, then have the appropriate decision owner settle it before dependent implementation. Routine source lookup within a settled task stays with the executor.

Prepare until the next action and result are clear, not to a fixed number of tasks, files or functions. Related work may execute together without returning to the Flow Agent after every internal step; independent groups still require actual host/working-directory support for parallelism. Completing a partial assignment proves only its assigned scope. Resolve its engineering owner only after that owner's full criteria, required checks, review and deliverables pass.

<a name="Plan直做与可选Todo"></a>
## One execution owner per scope

- Record `Execution: direct` or `Execution: todos` on a new/touched Plan. Prefer direct execution when its settled scope can stay with one supervising owner. Use Todos for separately assigned/tracked results, actual dependencies, required host work items, or an explicit user request. Session length alone does not require more documents. This is an artifact-level choice, not a new global configuration or approval round.
- **Direct:** the Plan owns engineering `Status:`, optional `By:`, real `Blocked by:`, its required completion checks and a short current evidence/pending-work record. Use the tracker's state vocabulary. Initialize ready only after applicable technical approval; never reset an existing claim or completed work on a rerun. Approval (`**状态**`) and human `Acceptance:` remain separate. No Todo file/issue or self-referential `Plan:` is needed.
- **Todos:** individual Todos own their Status, claims, criteria and evidence. The Plan holds design, validation strategy and a light index of actual task links/scopes, not copied task bodies, cases, statuses or logs. Reuse the declared tracker's existing work items; do not create a second master in a host or local directory. Packages P<N>, when useful or already present, group technical design; they are not a compulsory second task decomposition.
- Existing applicable Todos/claims/blockers remain authoritative. A direct marker overlapping their unfinished scope is a conflict, not permission to bypass them. Changing ownership needs explicit reconciliation of current work, claims and evidence. Preserve historical records; do not bulk-migrate artifacts to adopt this convention.
- For a legacy Plan without Execution, follow its actual applicable Todos when present. With none, planning may prepare direct execution from the approved design and known checks; a read-only query only reports the available evidence/missing setup. Historical Todos from a superseded scope/version do not alone force new Todo creation. An already completed scope is not unfinished merely because the new field is absent.
- A direct Plan reaches resolved only after **all its scoped engineering checks**, including required integration/browser checks, review and artifacts pass. If implementation passes but required verification remains, keep it claimed with the pending checks and handoff evidence; do not redispatch completed implementation. Long logs stay in existing test/host artifacts, linked from a compact current record.
- Native closure depends on artifact purpose: a Todo closes after engineering completion; a Plan also owns human functional acceptance and stays open/review-pending until applicable user acceptance and closure authority. A resolved direct Plan that is still open for acceptance is expected, not a Todo closure-sync failure. Native host execution tasks follow their own lifecycle and do not imply Plan acceptance.
- Dispatch only the assigned scope, relevant design/Spec rules and verifiable source references. Read further linked content as needed; do not pack all Plans, Todos and historical logs into every assignment. Preserve complete authoritative artifacts and mandatory checks.

<a name="Spec与多个Plan"></a>
## Spec to independent Plans

- When a Plan is needed, choose one or more peer Plans from the confirmed Spec's functional boundaries, coupling, change scope and independent verification. Keep a simple/coupled requirement in one Plan; split a complex requirement when it has independently deliverable scopes. Explain the chosen count and boundaries briefly, without adding a separate count-approval round.
- An explicit user count or grouping takes precedence over the AI's preferred split. Produce that many actual Plan artifacts, not one Plan containing that many P<N> packages. If the count/grouping conflicts with complete coverage, nonempty scopes or independence, explain the concrete conflict and ask before choosing an alternative; do not silently change the number, omit work or create empty Plans.
- Peer Plans collectively cover the confirmed implementation scope without duplicate ownership. Each must be implementable and verifiable from the agreed baseline/stable existing contracts, without another new peer Plan's output as a prerequisite. Do not split frontend/backend/testing phases into nominally independent Plans. Resolve shared-contract changes and overlapping mutable boundaries before claiming independence; do not hide cross-Plan coupling in Todo blockers. Independence does not bypass runtime locks, shared-file conflicts or Git permissions.
- Each Plan records `Parent:` (the Spec), `Spec:` (its applicable version), and `Scope:` (the owned requirement/acceptance subset, using actual criteria or section references). It owns technical review, the selected execution path and scoped functional acceptance. A legacy singleton without Scope may cover the whole Spec when unambiguous. Optional P<N> is internal to one Plan; qualify it with the Plan file/issue.
- The Spec lists current Plan references and scopes under `Plans:`; legacy singleton `Plan:` remains valid. Read both forms and deduplicate by actual identity; conflicting listings require reconciliation. Reuse an existing Plan by its Spec identity and scope, not only by title/count. Re-running planning does not create duplicates; a requested repartition must account for existing scopes, claims and completed work before changing ownership.
- When Plan writers run separately, each owns its scoped body; designate one coordinator to merge the Spec/INDEX Plan list from fresh sources without losing peer references. Do not let concurrent writers replace the registry with only their own Plan.
- Change only affected Plan decisions, approval/acceptance and Todos. An unaffected Plan may retain an earlier Spec binding when the current confirmed change record explicitly proves its scope/contracts remain unchanged; an older version alone is neither invalid nor sufficient evidence of validity. Navigation-only reference updates do not reset review or acceptance. Historical Todo versions/states are not rewritten merely because another Plan changed.

<a name="基础模型"></a>
## Base model

- Initialization guides the user through the current tool's actual available models or explicit `inherit`, saved in `docs/agents/execution-mode.md` under `基础模型`. Templates hard-code neither a model nor provider.
- Dispatch passes that confirmed ID through the tool's supported parameter. `inherit` uses native inheritance; inline keeps the main-session model.
- Without a configured selection, use tool defaults and complete selection guidance on initialization, never silently choose. Report unsupported IDs and incompatibility rather than substituting a model.
- Pi builds read the explicit `--project-root`; `DEV_FLOW_MODEL` can override once. Without an explicit choice, omit `model`.

<a name="tracker-产物与-plan-引用"></a>
## Tracker artifacts and Plan references

Read the tracker declaration. Each artifact has one current authoritative store:

| Artifact | Local tracker | GitHub/GitLab tracker |
|----------|---------------|----------------------|
| Spec | `.scratch/<feature>/spec.md` or version file | Spec issue under the declared version convention |
| Plans | Existing singleton `plan.md`; new peer scopes use `.scratch/<feature>/plans/<scope-slug>.md` | One independent issue per Plan/scope, current approach in its body |
| Optional Todo | `.scratch/<feature>/issues/<NN>-<slug>.md` | One independent issue each when separate execution tracking is needed |

Separate execution artifacts are **Todos (待办)**. Use `Todo`/`Todos` in their new titles, headings, Plan indexes and status reports; a directly executed Plan keeps its Plan identity. Internal references to a “ticket” mean a Todo. Existing paths, state values and `per-ticket` configuration remain compatible.

Legacy `[Ticket]` titles, `ticket` type labels, and Ticket-based tracker examples remain readable aliases, not the naming for new Todos. Match existing work by provenance and scope, including both `todo` and legacy `ticket` results when filtering by type and deduplicating by issue identity. Reuse matching items without bulk-renaming/relabeling history or recreating issues to adopt the new name.

- Remote titles may use `[Plan] <Feature> — <Scope> 实施蓝图`. Each Plan's `Spec:` identifies its applicable version; the Spec backlinks all current Plans, and each Plan lists only its own Todos. Reuse the same artifact for the same scope rather than duplicating it.
- Todos separate Spec version from the actual Plan identity. Use `Plan: plans/import.md` or the real remote issue; add a relevant existing P<N> when useful, e.g. `plans/import.md#P1`, legacy `plan.md#P2`, or `#101 / P1`. Do not invent packages just to satisfy a reference. P1 in another Plan is a different design group.
- Keep the remote current plan out of Spec comments and avoid a second local master. Comments hold discussion, approval evidence, and change reasons; the body holds the approach and `**状态**: 待 review` or `**状态**: 已批准（日期）`.
- Native open/closed does not establish plan approval or remove execution restrictions. Read the stamp and actual authorization.
- `/flow-amend` updates the same affected Plan artifacts, not plan-vN, preserving unaffected scopes. A confirmed new independent scope may add a Plan under the count/grouping rules. Retain the Spec-version convention; issue numbers do not determine versions.
- When continuing an old comment-only plan, migrate its current content into an independent issue, retain history/evidence, and update touched references. Read-only queries only recommend migration.

Optional Spec HTML is a derived reading snapshot; `/flow-spec` asks per invocation and generates it only when requested. The Markdown file or remote issue remains authoritative, including approval/acceptance. Link only actual files or verified, authorized deployed pages, and keep source/version provenance. If a touched Spec changes, refresh HTML only when the request includes it, or mark/remove its current-reading link as stale while preserving the historical file. Existing HTML alone is not consent for new generation or publication.

<a name="归属层级与列表展示"></a>
## Ownership and navigation

Default hierarchy: **Spec → Plans (1:N) → optional Todos**. Direct execution ends the artifact tree at its Plan; zero Todos is valid. Link an explicitly identified Epic above the Spec without manufacturing another parent. Parent identifies ownership, Spec the applicable version, Plan the actual approach/optional design group, and Blocked by execution dependencies. Each Todo has one direct Plan owner.

| Artifact | Parent reference |
|----------|------------------|
| Spec | Explicit user/tracker Epic, otherwise none |
| Plan | Current Spec file/issue |
| Todo | Plan file/issue without P<N>; if omitted, use Spec, then an explicitly given Epic, otherwise `none (单票小改动)` |

Infer missing legacy Parent only from explicit Plan/Spec and label the inference, never from similar titles/numbers/directories. Fill ownership in touched artifacts rather than bulk-rewriting history. A historical ticket continued by a new version is not its ownership parent.

### Local files

- Retain flat spec*.md, existing plan.md and issues/<NN>-<slug>.md. New peer scopes may use plans/<scope-slug>.md; do not move old artifacts or create P<N> package directories merely to mimic the tree. Metadata paths remain feature-relative; Markdown links resolve from their containing file.
- Create/update feature INDEX on first save. Keep [effective and pending Spec links](#spec-review) distinct. List every current Plan, actual nested Todos and applicable Spec provenance, preserving history. Continue optional Todo numbering across the feature.
- INDEX Markdown links are relative to INDEX and must locate real files. Missing/intentionally omitted artifacts use none/reason rather than placeholders or broken links. Label historical versions/tickets; all tickets on one Plan are not necessarily the current execution layer.
- INDEX is navigation/current-version provenance, not copied plan text, ticket Status, or approval. Read state from originals. Reread relevant references before writes and report concurrent conflicts rather than overwriting.
- Root `.scratch/README.md` links features to their INDEX, preserving other notes. Legacy work without INDEX may link its directory. Queries do not create indexes.

Example containing actual existing artifacts only:

```markdown
# Feature: export
**当前版本**: [spec-v2.md](spec-v2.md)
**待审规格**: [spec-v3.md](spec-v3.md)
Plan: [plan.md](plan.md)

## 层级
- [Spec v2](spec-v2.md)（当前）
  - [Plan](plan.md)
    - [Todo 04 JSON 导出](issues/04-json.md) — P2 / Spec v2
    - [Todo 01 CSV 导出](issues/01-csv.md) — P1 / Spec v1（历史）

## 演进
- [v1](spec.md)：CSV 导出
- [v2](spec-v2.md)：增加 JSON 格式
```

### GitHub

- Create/verify native parent/sub-issue relationships matching Parent. Reuse the same parent and issue on retries. Retain body references; Markdown backlinks alone are not native synchronization.
- Titles use `[Spec]`, `[Plan]`, `[Todo]`; type-label defaults are `spec`, `plan`, `todo` (Epic only when it exists). Reuse explicitly configured equivalent type labels, except legacy `ticket` is only a compatibility alias for existing work. Create needed missing labels when permitted; otherwise retain title classification and report unsynchronized labels, without recreating issues.
- Inspect actual CLI create/edit/view help. If hierarchy flags are absent, use gh api or an available connector for the [Sub-issues API](https://docs.github.com/en/rest/issues/sub-issues). `sub_issue_id` is the actual numeric issue **id**, not its issue number.
- Read the child parent and destination child list before adding. Authentication errors, 403, or unexplained 404 are not no-parent evidence. Do not force-replace a foreign parent; report expected/actual. Only the verified same-feature Spec migration below may reparent. After a failed write, read actual results and report the unsynchronized relationship/cause; do not loop or duplicate issues.
- Projects is optional. Use the specified/configured Project; otherwise do not create one or block ordinary Issues work. Table **View → Show hierarchy** can show Parent issue/Sub-issue progress. Repository Issues remains the classification/filtering view; do not promise the same tree. See [hierarchy view](https://github.blog/changelog/2026-03-19-hierarchy-view-in-github-projects-is-now-generally-available/).
- GitLab retains logical fields and its own conventions. Discover actual platform/tool permissions; do not apply GitHub endpoints blindly. Report unsupported native display while keeping body provenance.

### Version evolution and state

`/flow-amend` preserves each existing Plan's identity and changes only affected scopes. The current Spec/INDEX lists all applicable Plans, including explicitly unchanged scopes. Update affected Plan Spec/Parent references; navigation-only updates to other Plans are allowed when needed but do not reset their decisions, approval, acceptance or completed work. Preserve historical Todo versions/states and attach new Todos to their actual owning Plan.

If Spec versions share one issue, native Plan parenting is unchanged. If a version gets a new Spec issue, migrate current Plan navigation only after verifying each old parent equals the prior Spec of this same feature, the move is authorized, and a fresh read shows no concurrent change. Historical Todos keep their owner/version. An explicitly unchanged Plan may retain its earlier binding with current-scope provenance; report the actual native relationship rather than pretending every parent migrated.

Tree shape, child-close ratios, and folder layout prove neither approach approval nor functional acceptance. Do not close parents, promote state, or release dependencies on that basis. `/flow-status` reports actual version/state/relationship conflicts without repairing them.

<a name="ticket-字段"></a>
## Todo fields

One file/issue per ticket. Minimal template:

```markdown
## [Todo] 02: 评论数据模型与基础 API
Status: ready
Parent: plan.md
Spec: spec.md
Plan: plan.md#P2
Blocked by: 01-prefactor

**描述**: 已登录用户在可评论的文章下创建评论并查询。沿用 Plan 中的鉴权和错误约定，回复不在本票范围。
**测试 seam**: HTTP API
**验证方式**: 在已有 API 测试文件中补充行为用例，复用 fixtures，先复现失败再实现
**验收标准**:
- 登录用户提交合法评论返回 201，随后的列表查询按 ID 找到相同内容。
- 未登录提交返回 401，查询确认未产生新评论。
- 已有评论列表回归通过。
```

- Parent is direct ownership, not a blocker; an absent Plan does not force creating one.
- Spec identifies its version. Local paths are feature-relative; remote references identify the authoritative version.
- Plan identifies the actual file/issue, optionally its existing package, independently of Spec provenance.
- Blocked by lists ticket numbers/names/issue references, or none, including explicit external conditions.
- Small changes may declare Spec/Plan none with reasons. Put omitted boundaries, technical decisions, seams, and criteria in the confirmed ticket rather than requesting nonexistent documents.
- `**验证方式**` records strategy, existing test locations, or commands. For old tickets choose/record applicable validation; non-runtime changes may mark the seam inapplicable with a reason.
- Read legacy `**来源**: plan P<N>` / `**来源**: spec-vN`, `**依赖**:`, and `**阻塞**:` by meaning. Report conflicting repeated fields rather than guessing or ignoring blockers. Normalize only touched fields in new work.

<a name="验证方式与测试组织"></a>
## Validation and test organization

Discover the framework, commands, matching seams/tests, and fixtures before selecting checks by change semantics, not just extension. Preserve checks explicitly required by the Spec/plan/ticket/user; failure, missing setup, or file-count concerns do not justify downgrading them.

| Change | Default validation |
|--------|--------------------|
| Behavior, API contracts, bugs | Reuse/extend meaningful behavior tests at the agreed seam; observe failure before implementation, reusing an accurate existing failure |
| Pure refactor | Relevant regression before/after; add characterization if coverage is insufficient, not artificial failures |
| Pure docs/comments/wording without contract changes | Check links, formatting, rendering, commands, or content; no source-keyword self-tests |
| Config/build/dependencies | Applicable parse/type/build/controlled smoke checks; add behavioral regression for actual logic or defects |
| Styles/layout only | Actual required viewports/states and existing visual coverage; behavior changes still need behavior checks |

Skill instructions or workflow documents that change decisions need observable behavior validation, such as isolated scenarios. Markdown extension alone does not make keyword checks sufficient.

**Test organization:** Reuse test files and fixtures, parameterizing/subtesting related cases. New files need a missing independent boundary or project convention, with a reason; impose neither a file-count ceiling nor one giant file. Reuse coverage that already demonstrates acceptance. Additional unit/service/API/E2E layers should cover distinct risks rather than duplicate each other. Assert observable behavior/contracts, not implementation copies or string presence; fewer files must not weaken checks.

**Regression versus probes:** Keep valuable regressions in the maintained suite. Put one-off probes/harnesses in system temp storage and record results. Remove only this run's temporary artifacts, not preexisting tests. When moving a probe into maintained tests, establish equivalent coverage first. Report chosen strategy, reused/new locations, actual commands/results, and justified exclusions; failed/unrun mandatory checks remain blockers.

**Resumable evidence:** For each required check, retain the scenario or scope, tested revision or working-tree changes, environment, command or action, expected and observed result, and `passed / failed / blocked / unrun` with any reason. Record a compact result or durable evidence link with the actual owner, including unresolved work. Group shared checks by the criteria they cover. Redact credentials and private data. A later pass must apply to the same behavior, code and environment.

<a name="状态与依赖"></a>
## States and dependencies

New trackers default to ready/claimed/resolved/parked and `ready → claimed → resolved`:

| State | Meaning | Releases ticket dependencies |
|-------|---------|-------------------------------|
| ready | Available | No |
| claimed | Executing, or required checks failed/unrun | No |
| resolved | The execution owner's implementation, required engineering checks, review and deliverables pass; closure follows artifact purpose | Yes |
| parked | Awaiting an external condition/decision | No |

- The main session checks evidence and resolves automatically; executing children only report. Keep failed/unrun checks, incomplete scope, or blocking review findings claimed (or declared parked for an external block). Do not transfer engineering failures into upper acceptance to justify closing.
- For a Todo, local Status resolved plus evidence is closure; remotely synchronize its body, close, and reread state. GitHub may use [`gh issue close <引用> --reason completed`](https://cli.github.com/manual/gh_issue_close) or an equivalent. On failure, report engineering complete/closure unsynchronized without reimplementing or retrying indefinitely. For a direct Plan, resolved records engineering completion only; keep its acceptance owner open/review-pending under the direct-execution rules.
- Resolved releases ticket dependencies, but explicit external validation/publication/delivery conditions remain separate. Deferred commits do not block closure; record branch/worktree and committed/uncommitted facts rather than calling closure publication.
- Code-complete is legacy compatibility only. Preserve its declared dependency semantics and require evidence. Before adopting this flow, align the current repository's completion declaration; then verify this ticket and finish it. Do not bulk-migrate history or close from the old value alone. `/flow-status` never writes.
- Commit/push still needs explicit authorization; its checkpoint is not a ticket-closure gate. A later cleanup/regression may reopen affected engineering tickets with reasons and dependency review, not merely because human functional acceptance is pending.

<a name="功能验收与票级关闭"></a>
## Functional acceptance and ticket closure

- Human acceptance for a Todo belongs to its owning Plan's scope, otherwise the current Spec. Multiple Plans own separate acceptance subsets and may be reviewed/accepted independently; one blocked Plan does not undo another's accepted scope. Each acceptance item has one mutable owner. The Spec links these entries and derives overall coverage; retain genuinely Spec-wide integration/acceptance items there without duplicating Plan-owned states. When both are intentionally omitted, keep human follow-up in an existing feature record/report.
- Each owner records `Acceptance: pending / accepted / changes-requested`, its scoped items, Todo links and actual user evidence. Technical approval, a requested Plan count and Git authorization are not functional acceptance. Transfer only the corresponding Spec-owned items when a Plan takes ownership; preserve records and leave links, not duplicate independent states. A user review may cover several Plans explicitly without requiring a separate conversation per Plan.
- Hand off human experience/functional-device checks with their source tickets and unverified facts. Do not move failed/unrun automated, integration, or explicitly required engineering-device checks upward under another name. Report engineering and human acceptance independently.
- For each Plan, verify its direct engineering record or applicable Todos plus required Plan-wide checks. Zero Todos, resolved children or a resolved direct Plan do not establish human acceptance or peer/Spec closure. Only actual user functional acceptance plus engineering completion records accepted at that owner. Close/verify that scoped acceptance issue separately; the Spec still needs full coverage, distinct global checks and applicable user/closure authority.
- User-reported issues record changes-requested at the affected scope. Add scoped follow-on work or reopen a specific regression, not all historical Todos. /flow-amend resets only changed acceptance scope while retaining prior evidence; verify unchanged-scope provenance before carrying other Plans forward. Counts or all child issues closing do not alone authorize closing the whole Spec.
- `/flow-status` reports engineering progress, native closure sync, and acceptance separately. Missing Acceptance/evidence remains unknown; child counts, approach approval, Git activity, or closed parents do not prove user acceptance. INDEX remains navigation only.

<a name="改动规模与输入"></a>
## Change size and inputs

Regular features use Spec for product behavior and an approved Plan for implementation design, followed by Do. Todos are optional execution records chosen by ownership/tracking needs rather than a size quota. A confirmed small Todo may intentionally omit Spec/Plan and contain those decisions itself; preserve this path and its checks. Tiny unticketed work still leaves an existing-document/changelog record.
