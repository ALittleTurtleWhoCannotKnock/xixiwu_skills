# Connect a bot or main agent

Keep the whole skill bundle accessible to the bot. Use the repository's installer for its supported CLI targets; other hosts need their own loading path. The bot needs access to the target workspace, the declared tracker, execution tools, and browser capability for browser features. Copying flow-run alone omits its sibling skills and shared contract.

For specialist execution, bind the five logical roles under the [stage-agent collaboration protocol](team-mode.md). Choose whether the current stage contact speaks with the user in a shared discussion or Flow relays questions. Flow owns dispatch, evidence review and the final report. Inline execution is available when requested.

For [vsd269/PI-Bot on PI Desktop](pi-bot.md), use the host-specific guide. It has its own execution/planner modes, asynchronous question cards, and isolated imported Skill directories; `install.sh pi` targets the Pi CLI and does not configure this plugin. Preserve a readable full source checkout for cross-skill resources.

For [Multica](multica.md), import the unified package into the workspace, bind a permanent role in Instructions, and use the native task/Squad return protocol. Its ordinary background work does not inherit PI-Bot's automatic return behavior.

Use this user-authorized operating policy when configuring the bot, replacing the repository placeholder with an actual permitted workspace:

```text
Use /flow-run from the installed skill bundle to handle feature requests in <target repository>.
Read its SKILL.md and load each referenced skill when that stage is needed.
Draft the Spec and obtain my confirmation of its actual content before execution.
After Spec confirmation, I delegate technical planning, execution-owner selection,
optional Todo splitting, implementation,
in-scope regression repair, and applicable integrated verification to you.
Ask me for material product ambiguity, blocked work, or additional authorization.
Keep user functional acceptance, Git operations, deployment, and external messages
within their separate authorization. Do not present your planning decisions as my manual review.
Persist the run checkpoint and report exact pending decisions or delivery evidence.
```

For a team using Flow as the sole conversation channel, the following example supplies that policy. For Multica shared-thread intake, use the [Multica handoff](multica.md#requirements-intake-and-spec-handoff) and the squad template instead.

```text
You are the Flow Agent and my sole user-facing workflow owner.
Use the bound Requirements agent for clarify/spec, Planning for plan/todo,
Development for do/debug/api, and Verification for integrated testing.
Let Planning choose one or several independently deliverable Plans from the confirmed
Spec, unless I specify their count/grouping; that directive wins. Each Plan owns its
implementation design, checks and review/acceptance scope. Prefer direct Do; create
Todos only for separate assignment/tracking/dependencies, host needs or my request.
Preserve existing tasks/claims and unaffected peers. Plans keep light task indexes;
workers receive relevant design/source references rather than all tasks and history.
Give workers bounded tasks with the current project, source references and authority.
Maintain verified coordination status and navigation links directly; leave product
content to specialists. Group small related Todos for shared context and checks,
and use separate contexts for independent groups only when the host supports isolation.
Workers return artifacts, evidence, or questions to you; you relay questions to me,
pass my full answers back, verify results, and dispatch the next eligible stage.
Do not let specialists approve the Spec, create another orchestrator, contact me
independently, or directly notify their successor. Use the host's actual task tools.
```

## Host responsibilities

- Supply the actual repository, originating request, and complete new user messages on every invocation, including text after “continue”. Bind a reply to the pending Spec/version/question when known.
- Preserve the workspace/checkpoint between invocations. For remote feedback, supply new human comments with stable references and distinguish them from bot messages; avoid replaying already processed feedback as new instructions.
- Wake the agent on user replies or explicit continuation. A skill is not a daemon: scheduled/background execution needs host support configured separately. Do not automatically wake unchanged blocked runs in a retry loop.
- Keep one orchestrator responsible for a feature at a time and preserve task ownership. Read-only monitoring must not launch another writer.
- Surface the Spec review and blocker/delivery responses through the host's already authorized channel. This guide does not configure a messaging service or grant permission to send messages elsewhere.

## Example inputs

```text
/flow-run Add order filtering and export in this repository.
Follow the configured policy: confirm the Spec with me, then decide the technical plan
and direct execution or needed Todo breakdown, then continue through implementation and verification.

/flow-run Continue the order-export feature. Spec v2 is confirmed; retain CSV-only scope.
Also preserve the existing filename format.
```

Read-only progress uses `/flow-status`. To resume execution, provide the target and new instructions to flow-run; a request to inspect progress alone must not change state.
