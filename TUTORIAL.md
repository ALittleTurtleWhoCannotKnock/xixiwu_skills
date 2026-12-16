# Dev Flow Skills User Guide

**English** | [简体中文](./TUTORIAL.zh-CN.md)

A development workflow you control: initialize → clarify requirements → define the Spec → plan → implement and verify. Add separate Todos when needed. Supporting skills cover debugging, cleanup, API contracts, and session export. Works across Pi, Codex, and Claude Code.

> This guide is a narrative walkthrough. Each skill's **authoritative definition** is its `SKILL.md`; execution sub-agents follow the **execution logic** in `_agents/*.prompt.md`.

---

## Installation and updates

Obtain the complete repository in a separate directory and review its source. Preview with `./install.sh all --dry-run`, then run `./install.sh all` after review. Replace `all` with `pi`, `claude-code`, or `codex` to select one CLI. For Git updates, review incoming changes before `git pull --ff-only`, then preview and rerun the installer. See the [README](./README.md#installation-and-updates) for installation paths, backups, and legacy migration.

Skills and shared prompts link to the same checkout. Existing model selections and other agent frontmatter are preserved. After installation, run `/flow-init` in your own project to choose its base model and other settings; installation does not replace that step.

## Workflow at a glance

```
/flow-init       Initialize the workflow, or fill missing settings
    ↓
/flow-clarify    Align requirements
    ↓
/flow-spec       Save a draft for user review of the behavior and test boundaries
    ↓
/flow-plan       Prepare the implementation design, with applicable approval
    ↓
/flow-do         Implement and verify a direct Plan or actual Todos

Optional: /flow-todo creates separate tasks when needed.

    └─ Backend endpoints involved → /flow-api (extract API contracts)
```

Supporting skills: `/flow-amend` for changes to an implemented Spec, `/flow-debug` for debugging, `/flow-simplify` for cleanup before committing, `/flow-export` for session export, and `/flow-api` for API contracts.

### Stage reference

| Your situation | Command | Output |
|----------------|---------|--------|
| Let a Bot advance the whole feature | `/flow-run` | Engineering delivery after Spec confirmation, with resumable progress |
| Set up a new repository or fill missing languages | `/flow-init` | Four settings: tracker, commit strategy, execution mode/model, and languages |
| Requirements are still informal or might be misunderstood | `/flow-clarify` | Aligned requirements and CONTEXT.md |
| Requirements are aligned and need a reviewable document | `/flow-spec` | Spec with seam analysis and Mermaid diagrams, saved to the tracker |
| Spec is confirmed and needs an implementation approach | `/flow-plan` | Mechanisms, change anchors, validation strategy and applicable technical review |
| Independent execution ownership/dependencies/tracking are needed, or you request Todos | `/flow-todo` | Separate bounded work items; an approved direct Plan can skip this stage |
| A Plan or actual Todo is approved and ready | `/flow-do` | Verified scoped code, engineering evidence and separate functional acceptance |
| Do is complete and you want a local test pass | `/flow-e2e` | Real browser actions and pass/fail/untested results; no new test files by default |
| An implemented Spec changes | `/flow-amend` | Pending delta → human confirmation → promotion and scoped Plan updates |
| Check current progress | `/flow-status` | Read-only stage, Status, blocker, and next-action snapshot |
| A backend Todo involves endpoints | `/flow-api`, triggered by /flow-do | API contract fragments |
| Prepare a commit | `/flow-simplify`, triggered by /flow-do | Cleaned-up code and a human checkpoint |
| Investigate a difficult bug | `/flow-debug` | A fix and regression coverage |
| Preserve a session | `/flow-export` | session.md and session.jsonl |

---

## Stage 0: Initialize — `/flow-init`

**Run once for a new repository; missing settings can be filled separately.** The agent discovers the tracker, confirms commit/execution/language preferences, and saves them under `docs/agents/`.

### Four settings

| Setting | File | Choice | How it is selected |
|---------|------|--------|--------------------|
| Tracker | `issue-tracker.md` | GitHub, GitLab, or local `.scratch` | Discover git remote, gh/glab CLI, and existing .scratch |
| Commit strategy | `commit-strategy.md` | per-ticket or squash | Inspect git log and confirm with you |
| Execution mode and base model | `execution-mode.md` | subagent or inline; model used for dispatch | Ask for mode; in subagent mode, list actual models and let you choose an ID or inherit |
| Interaction and artifact languages | `language.md` | Two independent choices; they may match or differ | Confirm proposed languages, reuse explicit choices, and never save guesses |

### Run

```
/flow-init
```

The agent reports its findings, for example:

```
Discovery:
- git remote: none
- .scratch/: absent
- git log: mostly large commits (suggests squash)

Proposed setup:
- Tracker: local, because there is no remote
- Commit strategy: squash? Please confirm.
- Execution: delegate by default? (A: sub-agent / B: inline main session)
- Languages: choose interaction and artifact languages separately.
  For example, Chinese conversation and English documents; please confirm.
```

If you choose delegation, the agent lists models actually available in the current tool, or lets you explicitly inherit the main session's model with `inherit`. It saves the choice in the base-model field (`基础模型`) of `execution-mode.md`. Templates contain no preselected model. Pi reads that project configuration when generating agents; other tools apply the choice in their supported dispatch format. A model that has not actually been called is reported as unverified at runtime.

Languages are confirmed and saved before generating subsequent documents, using the fixed keys `interaction_language` and `artifact_language`. With Chinese interaction and English artifacts, questions, review summaries, and `/flow-status` explanations use Chinese, while Spec/Plan/Todo prose uses English. Protocol fields and state values are not translated. A temporary override affects only the requested channel for that task. Original session exports are never translated because an artifact-language preference changed.

### Output

```
docs/agents/
├── issue-tracker.md    # Tracker: one source of truth
├── commit-strategy.md  # Commit strategy and /flow-simplify timing
├── execution-mode.md   # Execution mode and confirmed base model
└── language.md         # Confirmed interaction and artifact languages
.scratch/README.md      # Local tracker only
AGENTS.md               # Root pointers for developers and agents
```

**Preferences are defaults with task-specific overrides.** A small Todo can run inline even when the project defaults to delegation. Asking for a Chinese Plan this time does not change the project's English artifact default. Filling missing languages in an older project preserves models and other settings and does not translate existing documents.

---

## Stage 1: Clarify requirements — `/flow-clarify`

### When to enter

- You have a feature or change to make.
- Requirements exist only in your head or chat history.
- You want to avoid misunderstandings.

### Run

```
/flow-clarify
```

The agent asks focused follow-up questions, exploring unresolved branches after each answer until the requirements are clear.

**Example conversation:**

```
You: I want to add comments to the blog.

Agent: A few questions:
1. Must commenters sign in?
2. Are nested replies supported?
3. Do comments need sensitive-word filtering?
4. How should comments be sorted?

You: Require sign-in, support nesting and filtering, newest first.

Agent: Understood. What is the nesting-depth limit?
```

### Output

- An unambiguous requirements description.
- An updated root `CONTEXT.md` domain glossary, created if absent.

**This is interactive and stays in the main session.** It needs a conversation with you rather than an isolated sub-agent.

---

## Stage 2: Define the Spec — `/flow-spec`

### When to enter

- Requirements from Stage 1 are aligned.
- You need a reviewable, traceable product document.

### Run

```
/flow-spec
```

First choose whether this invocation should also generate an HTML Spec reading view. Reuse an explicit choice already in the request. Without an answer, do not save a guessed preference or generate HTML. The choice is for this invocation only, never a project/global default.

The agent reads `docs/agents/issue-tracker.md`, then:

1. **Analyzes test seams:** prefer the highest existing boundary and confirm it with you.
2. Introduces the users, goal and scope, then writes a section for each **named page or feature**. Find a control there to see when it is available, what happens on use and where the user goes next. When a page has known controls but no usable mockup, a labeled plain-text wireframe shows their grouping and flags suggested placement. Available prototypes, wording and spoken feedback appear with the behavior they describe. For a CLI or background workflow, look up the business operation. A flowchart connects the journey, a sequence diagram shows who responds when, and concrete acceptance examples and written impact close the Spec.
3. Saves it to the declared tracker:
   - Local: `.scratch/<feature-slug>/spec.md`.
   - GitHub/GitLab: a Spec issue.

Keep reusable domain terms in root `CONTEXT.md`. Keep feature-specific limits with the Spec. For cross-document work, reuse or assign stable scenario IDs. Walk each feature through success, failure and important boundaries. Check that data and destinations agree across text, both diagrams and acceptance examples. See the [notification walkthrough in Chinese](./_agents/examples/notifications.zh-CN.md).

A draft carries `Revision: v1-r1` and `Spec review: pending`. INDEX links it under `**待审规格**` with `**当前版本**: none` before first confirmation. After user review of the saved behavior and test boundaries, record `Spec review: confirmed (v1-r1, actual reply reference, scope)` and promote the link. Review changed product revisions again. Navigation edits preserve confirmation. Use actual evidence for legacy Specs.

If an Epic is specified, it owns the Spec; otherwise the Spec is the feature entry. Local mode creates `INDEX.md` and `.scratch/README.md` navigation from this stage onward. GitHub uses native parent/sub-issue relationships and type labels.

When HTML is requested, generate it from the saved Spec. Local output is usually `spec.html` beside the source, or `spec-v2.html` for a versioned Spec. The contents links follow the actual source headings, including those of an older Spec. Keep references beside their rules and preserve the source, version, generation time and chosen language. Without a request, do not load the HTML template or create a reading file or entry point.

For a remote tracker, the complete Spec stays in its issue; local HTML is a reading snapshot. Add an online link only when an authorized publishing channel exists and its address is verified. Otherwise deliver the local file without presenting a machine path as a shared URL or automatically committing, enabling Pages, or deploying. If an old view is not refreshed after a Spec change, mark it stale or remove its current-reading link while retaining the historical file.

**This is interactive and stays in the main session.**

### Output

- A product-behavior Spec with actors/preconditions, precise rules/state/exception outcomes, observable acceptance examples, functional/sequence flow, agreed seams and module impact. Unknown material product decisions stay visible for confirmation; diagram labels do not replace written rules.
- An additional HTML reading view only when explicitly requested, with actual verification results. Opening the page does not approve the Spec.

---

## Stage 2.5: Plan the implementation — `/flow-plan`

After Spec confirmation, prepare a technical design that development can execute without choosing missing product policy or architecture.

```
/flow-plan
```

AI chooses one or several independent Plan scopes unless you specify count/grouping. Honor that directive; show actual coverage/independence conflicts rather than inventing empty Plans. Each scope is implementable from the agreed baseline, without another new peer Plan's output. P1/P2 are optional internal design groups, not separate Plans.

Each Plan explains:

- The actual baseline, reusable capabilities and the chosen end-to-end implementation path.
- Responsibilities, data/contracts and the relevant state/validation/consistency/failure mechanisms; explain why the parts produce the Spec's observable outcomes rather than listing components.
- Grounded change anchors, important implementation order, risks and scoped engineering checks, using existing tests/fixtures where possible. Verify existing attachment points before work and future targets at their creation phase.
- Its functional-acceptance subset and the actual user/delegated technical approval. Material unresolved decisions remain visible and block dependent execution.

During [readiness review](./flow-plan/SKILL.md#readiness), trace each scenario group to its mechanism, change anchor, verification action and expected result. Check the revision and scope of the `context.md` code brief and refresh stale evidence. Record material gaps in the Plan without adding another document or approval round.

Keep one artifact per scope: legacy `.scratch/<feature>/plan.md`, new `plans/<scope>.md`, or one independent remote Plan issue. Parent identifies the Spec, Spec its applicable version and Scope the owned criteria. Backlink the full Plans list from the Spec, retaining legacy singleton references. Remote bodies remain authoritative; comments hold discussion/evidence, not another blueprint. Maintain real local/native ownership and only the configured Project.

### Direct execution or separate tasks

The approved Plan normally proceeds to Do. Record `Execution: direct` and initialize its engineering Status only after applicable approval, with clear scope/checks and actual blockers. An illustrative approved direct record is:

```markdown
Parent: spec.md
Spec: spec.md
Scope: <actual owned requirement/acceptance references>
Execution: direct
**状态**: 已批准（真实批准来源／日期）
Status: ready
Blocked by: none
Acceptance: pending
```

The fixed approval field above retains its protocol spelling. A draft is not approved by copying this example. Status is engineering progress; Acceptance is actual user functional acceptance. Required Plan integration/browser checks must pass before engineering resolved, and the Plan acceptance owner stays open/review-pending until user acceptance.

Use `Execution: todos` and `/flow-todo` only for separately assigned/tracked work, dependencies, required host work items or your explicit request. Preserve existing current tasks/claims. The Plan keeps design and a light index; task bodies/cases/status/logs stay in their own records. A worker receives its assigned scope, relevant design and verifiable original references, reading further links as needed rather than receiving all Plans/history.

---

## Stage 3: Split Todos when needed — `/flow-todo`

### When to enter

- Separate assignment/tracking, dependencies, host requirements or your request calls for Todos under an approved Plan.
- Existing applicable Todos need continuation, or a confirmed small Todo intentionally omits a Plan. Session length alone is not a reason to create more documents.

### Run

```
/flow-todo
```

The agent:

1. **Identifies useful prefactoring:** make the change easy, then make the easy change.
2. Splits each Plan into **simple, bounded, verifiable engineering Todos** with known inputs, results, boundaries, and completion checks. A Todo need not span every layer; related small Todos may share execution and tests.
3. Records direct ownership in `Parent:`, the Spec version and actual Plan/package in `Spec:` / `Plan:`, and dependencies in `Blocked by:`.
4. Confirms granularity and dependencies, then saves to the tracker:
   - Local: `.scratch/<feature-slug>/issues/<NN>-<slug>.md`. Number feature-wide from 01, continue after the highest existing number, and put blockers first. Never merge all records into one file.
   - GitHub/GitLab: one issue per Todo.

Each Todo links its scenario and records inputs, boundaries, blockers and observable success criteria. Remotely use `Spec: <Spec version reference>` and `Plan: <independent Plan issue>`. Locally use `plans/<scope>.md` or the existing `plan.md`. Append `/ P<N>` or `#P<N>` only for a relevant existing design group.

New titles use `[Todo]`, with the default GitHub type label `todo`. Local titles, Plan lists, INDEX, and `/flow-status` groups use the same naming. Discover and reuse legacy `[Ticket]`/`ticket` aliases too; a naming difference is not a reason to recreate work.

The parent is the Plan, not a blocker or historical Todo being continued. Add actual local links to INDEX; on GitHub, synchronize native sub-issues, type labels, and the configured Project. Report unsupported capabilities, missing permissions, and parent conflicts rather than creating replacement issues to bypass them.

**This is interactive and stays in the main session.**

### Output

```
.scratch/blog-comments/
├── INDEX.md                 # Current Spec, Plan, and Todo hierarchy
├── spec.md
├── plan.md
└── issues/
    ├── 01-prefactor-extract-content.md
    ├── 02-comment-model-api.md
    └── 03-nested-replies.md
```

**Small single-Todo changes:** use `Plan: none (single-Todo change)` and, when appropriate, `Spec: none (reason)`. The confirmed Todo carries the necessary technical decisions, product boundaries, test seam, and criteria. Downstream stages do not request intentionally omitted documents. See the shared [fields and state semantics](./_agents/workflow-contract.md).

---

## Stage 4: Implement and verify — `/flow-do`

This stage has the most orchestration and demonstrates the separation of coordination and execution.

### When to enter

- The selected direct Plan or actual Todos have applicable approval and settled scope/checks.
- The actual engineering owner is executable, with blockers satisfied; a missing Todo does not block direct execution.

### Run

```
/flow-do
```

**The main session coordinates; execution follows execution-mode:**

```
Main session                              Sub-agent (execution-mode=subagent)
  │                                          │
  ├─ 1. Select an unblocked direct Plan/Todo   │
  │     For versioned features, read INDEX    │
  │     and verify applicable Spec/Plan scope │
  ├─ 2. Choose checks and existing test seam  │
  ├─ 3. Delegate ──────────────────────────→ implementer
  │                                          │ · Verify blockers
  │                                          │ · Reuse tests; implement and check
  │                                          │ · Review Standards + Spec, P0/P1/P2
  │                                          │ · Return a structured report
  ├─ 3.5 Correct direction errors             │
  │     ├─ Inspect actual architecture        │
  │     ├─ Correct the Todo and classify      │
  │     ├─ Review changed product rules again│
  │     └─ Redispatch; stop after two consecutive errors
  ├─ 4. Inspect report ←──────────────────────┘
  │     Are criteria met and checks passing?
  │     ├─ Endpoints → produce this Todo's required contract
  │     ├─ Full owner checks/review/artifacts pass → resolved; close Todos
  │     ├─ Direct Plan verification remains → claimed; hand off those checks
  │     └─ Human functional items → Plan, otherwise Spec
  ├─ 5. Commit checkpoint, following commit-strategy
  │     ├─ Delegate /flow-simplify
  │     ├─ Human checkpoint: your confirmation
  │     └─ Commit
  └─ 6. Plan/Spec functional acceptance
        Actual user acceptance → accepted; close the acceptance issue
```

**Key boundaries:**

- **Sub-agents do not commit or invoke /flow-simplify.** The main session owns those steps at the commit checkpoint, with your confirmation.
- **An uncovered decision stops execution and is reported.** The worker does not guess or expand scope; the product and execution decisions should already be settled.
- **A direction error triggers Step 3.5.** Update the owning Plan or small Todo for technical corrections. Review changed product behavior or validation boundaries with the user before revising the design. Stop for human alignment after two consecutive direction errors.
- **Never commit proactively.** Passing all checks does not replace the human checkpoint.
- **Engineering completion, functional acceptance, and Git are separate.** Once its implementation, required engineering checks, and review pass, a Todo becomes `resolved`, closes automatically, and releases downstream work. Under squash, upstream Todos need not be committed first. Plan/Spec Acceptance owns human functional review; neither an uncommitted tree nor pending acceptance delays a qualified engineering Todo.
- **In inline mode**, the main session follows `_agents/implementer.prompt.md` directly, with the same implementation and verification rules and no new sub-process.

Choose verification before implementing. For behavior and bugs, first reproduce failure in existing tests; for pure refactors, run before/after regression; for documents, configuration, and styles, use applicable checks. Reuse test files, fixtures, and parameterization for scenarios at the same seam rather than adding one file per Todo. Put temporary probes in a system temp directory and retain meaningful regression coverage. Failed or unrun required checks cannot be reported as complete.

### Output

- Working code with tests.
- Reviewed changes; cleanup and a commit only at the explicitly authorized checkpoint. Otherwise leave changes in the working tree.
- The actual owner's engineering record. Use `Engineering checks` for expected and observed results or blocked checks. `Functional acceptance` points to the human review. Only a user's functional verdict changes `Acceptance`.

---

## Supporting skills

### `/flow-run` — Bot/main-agent coordination

```text
/flow-run Implement order filtering and export. Confirm the Spec with me, then choose the technical approach and Todo split, and continue through development and verification.
```

The main agent reads existing settings, authoritative artifacts, and new messages, then resumes at the first unmet stage. It asks about substantive requirement ambiguity and presents the saved Spec for your confirmation. After confirmation, it reviews implementation-ready Plans and selects direct Do or actual optional tasks, preserving claims/dependencies. It hands only relevant design/source references to workers and routes remaining required checks to Verification; it does not redo passed implementation. Web paths use real `/flow-e2e` verification. Engineering Todos close automatically; human Plan/Spec acceptance remains separate. Commits, pushes, and deployment need their own authorization.

In a Multica feature issue, discuss the request with the Flow leader. When Flow shows you the scope summary, your agreement lets it commission a Spec. The Spec writer shares the saved version directly with you. Give edits in that thread or confirm the version you reviewed. The writer returns your decision to Flow, who arranges planning and development. Flow checks the returned evidence and gives you one report with the delivered behavior, outstanding items, code location and acceptance entry. Other hosts can use coordinator-relayed questions under the [team contract](./flow-run/references/team-mode.md).

After dispatch, Flow records how the worker result will wake it and ends its turn to release the project directory. A native Squad uses its member or child-stage return. A personally owned issue can use a one-time wakeup for that exact worker run. In the execution log, `waiting_local_directory` means the next run is already queued. See the [Multica return procedure](./flow-run/references/multica.md#collect-the-worker-result).

For this default run policy, explicitly choose no additional HTML for the `/flow-spec` invocation unless the request asks for it. Review test boundaries together with the Spec. Record delegated technical review and Todo splitting as authorized automatic planning, never as human review. Changed confirmed product scope returns to Spec confirmation. Required checks cannot be skipped.

Local `.scratch/<feature>/run.md` holds only source references, last action/evidence, pending questions, failed attempts, and the last processed message position. Actual progress comes from Spec/Plan/Todo records. With a remote tracker, it is a rebuildable coordination cache, not another local master. The host must wake the Bot on replies/resume and supply the complete message; the skill does not run as a persistent process. Use the [Bot setup policy](./flow-run/references/bot-setup.md).

For PI Desktop's [PI-Bot](https://github.com/vsd269/PI-Bot), see its [adapter guide](./flow-run/references/pi-bot.md). Choose a Bot with execution capability and let it read the complete skills checkout at a fixed location. Confirm the Spec through an `ask_user` card; the answer arrives as a new assignment. Skill imports are split into independent resource directories, so this repository's cross-directory references cannot be copied directly. A host task marked `completed` is not engineering evidence. The existing `install.sh pi` target installs for Pi CLI and does not configure the PI-Bot plugin.

### `/flow-e2e` — Local browser verification

After Do, you can say:

```text
/flow-e2e Start the app locally and run a test pass.
```

The agent derives scope from the latest Do, Todo, and Plan/Spec, starts or reuses the local service, and operates the completed feature in a real browser. It checks the main path and relevant exceptions, then reports actual outcomes, reproduction steps, and untested areas. It reuses known scope and asks only when the target, login, or required environment is unresolved. Verify the actual backend/data destination before startup and honor project read/write restrictions.

Use available browser tools or an existing project runner by default. A new E2E framework or maintained test files are not prerequisites. Opening a page is not proof the feature passes, and browser results do not replace human Plan/Spec acceptance. For required checks, the designated writer records the tested version, environment, expected and observed results, outstanding checks and evidence with the engineering owner. To retain regression coverage, explicitly ask to add maintained E2E tests for the flow, then follow the [maintained-test guide](./flow-e2e/references/maintained-tests.md), reuse or add tests, and actually run them.

### `/flow-simplify` — Code cleanup

**The main session sets scope from commit-strategy and delegates cleanup to `simplifier`.**

| Strategy | Trigger | Scope |
|----------|---------|-------|
| per-ticket | Before committing a direct Plan or Todo | That owner's diff |
| squash | Before the combined commit | Accumulated diff |

The sub-agent reviews and fixes reuse, quality, and efficiency issues, **without committing**, then reports. The main session shows the report and **waits for your confirmation** before committing.

### `/flow-api` — API contract extraction

**Triggered by `/flow-do` when a backend Plan or Todo involves public endpoints; it may also be invoked manually.**

The main session confirms the actual direct Plan/Todo endpoints and delegates code/test-backed extraction to contract-writer. Preserve `.scratch/<feature>/contracts/<ticket>.md` for Todos; direct Plans use `contracts/plan-<plan-slug>.md`, with the real Plan association. Preserve authentication structure and replace credentials and private values with placeholders. Separate implementation evidence, available test cases and observed execution results for each response.

### `/flow-amend` — Requirement changes

**Use when an implemented Spec changes, without restarting the whole workflow.**

Clarify only the increment → assess depth within affected scopes → register a pending Spec → confirm the saved revision with the user → promote it → update affected Plans in place → prepare direct execution or required optional Todos. Preserve unchanged Plans' implementation, approvals, acceptance, and historical Todos with explicit scope-applicability evidence. A new independent scope may add a Plan; do not copy an existing scope into a plan-vN document. Update only changed business flows and module impact.

Synchronize Parent/Spec navigation only with verified same-feature identity, a fresh read, and applicable authorization. Reference changes do not reset unrelated scopes. Historical Todos retain their version and state. INDEX/Spec lists all applicable Plans and their own Todos. `/flow-status` reports each Plan's engineering, closure sync, and acceptance read-only before summarizing the whole Spec; one Plan's state is not the feature's entire state.

### `/flow-export` — Session export

**The main session identifies the tool and confirms issue binding, then delegates conversion to `exporter`.**

Supports Claude Code, Codex, and Pi local JSONL storage, plus Cursor SQLite. Write both `session.md` (readable) and `session.jsonl` (raw archive) under `sessions/<project>-<issue>-<date>/`. This is faithful format conversion, not summarization.

### `/flow-debug` — Debugging

**Interactive; stays in the main session.** Six phases: build a feedback loop → reproduce/minimize → hypothesize → instrument → fix/regress → clean up. Establish a loop that can demonstrate failure before discussing a fix.

---

## End-to-end walkthrough: blog comments

This example deliberately uses separate Todos for independent tracking. A direct Plan instead uses its own engineering record and needs no issues directory.

```
Day 1 AM           Day 1 PM           Day 2 AM           Day 2 PM           Day 3 AM
    │                  │                  │                  │                  │
    ▼                  ▼                  ▼                  ▼                  ▼
/flow-init         /flow-clarify      /flow-spec         /flow-plan         /flow-todo
    │                  │                  │                  │                  │
    ▼                  ▼                  ▼                  ▼                  ▼
Four settings:     Requirements:      Product Spec:      Blueprint:         Split Todos:
- local tracker    - sign-in          - feature details  - decision table   - 01 prefactor
- squash commits   - max depth 3      - HTTP API seam    - packages P1..Pn  - 02 model/API
- sub-agent mode   - word filtering   - .scratch/        - risks            - 03 nesting
                   update CONTEXT.md    .../spec.md      (human review)     (dependencies/P)

Day 4
    │
    ▼
/flow-do for each Todo
    │
    ├─ Todo 01: red/green/refactor → engineering checks/review → resolved; release Todo 02
    │     Squash strategy: leave uncommitted; human functional items stay in Plan.
    ├─ Todo 02: same process; produce endpoint contracts immediately when required.
    ├─ Todo 03: same process; use preceding code and contracts.
    │
    ▼ All engineering Todos resolved; feature is engineering-complete, acceptance pending.
  Delegate /flow-simplify over the accumulated diff → fixes and report.
    │
    ▼ Human checkpoint: you confirm.
  Commit together only with explicit authorization. Deferring Git does not reopen Todos.
    │
    ▼ Functional acceptance in Plan, otherwise Spec.
  Actual user confirmation → Acceptance: accepted; close that acceptance issue.
  Closed Todos alone are not functional acceptance.
```

### Output tree

```
project/
├── AGENTS.md                              # Stage 0 pointers
├── CONTEXT.md                             # Stage 1 glossary
├── docs/
│   └── agents/
│       ├── issue-tracker.md               # Stage 0
│       ├── commit-strategy.md             # Stage 0
│       ├── execution-mode.md              # Stage 0
│       └── language.md                    # Interaction and artifact languages
├── .scratch/
│   └── blog-comments/
│       ├── spec.md                        # Stage 2
│       ├── plan.md                        # Stage 2.5, reviewed blueprint
│       ├── issues/                        # Stage 3
│       │   ├── 01-prefactor-extract-content.md
│       │   ├── 02-comment-model-api.md
│       │   └── 03-nested-replies.md
│       └── contracts/                     # /flow-api
│           ├── 02-comment-model-api.md
│           └── 03-nested-replies.md
└── src/                                   # Stage 4 implementation
```

---

## Key constraints

| Constraint | Meaning |
|------------|---------|
| Initialize first | Without `docs/agents/*.md`, flow-spec/flow-todo/flow-do ask for `/flow-init` |
| Stage order | Normal features: clarify → spec → approved plan → do; use optional Todos for actual execution tracking and preserve explicit small-change omissions |
| Artifacts drive execution | Spec → Plan → code, with optional actual Todos; simplified Todos carry intentionally omitted decisions |
| Settle decisions upstream | Product boundaries in Spec, technical approach in Plan, engineering criteria in Todo; human acceptance in Plan/Spec |
| State and Git | The full owner's checks determine engineering resolved; Todos close, direct Plans retain pending acceptance. Git and user Acceptance remain separate |
| Sub-agent boundaries | No commits or /flow-simplify; stop/report uncovered decisions; direction errors trigger Step 3.5 |
| Never commit proactively | Every stage/agent leaves changes in the working tree without your explicit instruction |
| Overrides | Four settings are project defaults; an explicit task request may override the relevant setting |
| Standalone interactive work stays in the main session | flow-clarify/flow-debug/flow-spec/flow-plan/flow-todo need a user conversation rather than isolated execution |

---

## Authoritative sources

- Skill definitions: each `<skill>/SKILL.md`.
- Execution logic: `_agents/*.prompt.md`.
- Shared fields and state semantics: `_agents/workflow-contract.md`; the target tracker's declaration owns its actual state vocabulary.
- Cross-tool adapters: `adapters/build.sh` generates agent files for each tool.
