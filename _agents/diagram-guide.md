# Diagram Guide — Mermaid

Use Mermaid source for dev-flow-skills diagrams: readable by agents, renderable by the supported documentation viewers, and reviewable as text diffs.

**Variants carry meaning.** Shapes/arrows are semantics, not decoration. Labels contain data; never remove them for layout. New display labels follow artifact language; supplied diagram data remains authoritative.

Use a project architecture flowchart with swimlanes for `.scratch/architecture.md`. Embed smaller business flowcharts and cross-participant sequence diagrams in Specs, keeping maintenance proportional.

## 1. Component types

Architecture nodes and call participants may use the seven archify componentType prefixes. Business workflows use actions/decisions instead and do not require component tags.

| Prefix | Meaning |
|--------|---------|
| `[frontend]` | UI/frontend |
| `[backend]` | Service/API |
| `[database]` | Storage |
| `[cloud]` | Cloud/infrastructure |
| `[security]` | Authentication/security boundary |
| `[messagebus]` | Queue/event bus |
| `[external]` | External actor/third party |

## 2. Cross-participant sequence diagrams

Embed the end-to-end interaction in the Spec alongside its functional flow. Use the participants named in the requirements. Protocols and internal components belong here only when the contract is already established.

| Syntax | Meaning |
|--------|---------|
| `A->>B: action` | Synchronous call |
| `A-->>B: (return) result` | Dashed return |
| `A-)B: (async) event` | Asynchronous/open-arrow message |
| `Note over A[,B]: text` | Branch, boundary, or placeholder annotation |
| `alt ... else ... end` | Conditional branch |
| `loop ... end` | Loop |
| `actor U as user` | External actor |

Syntax template:

```mermaid
sequenceDiagram
    autonumber
    actor user as 用户
    participant fe as [frontend] WebApp
    participant be as [backend] API
    participant sec as [security] Auth
    participant db as [database] DB

    user->>fe: 提交评论
    fe->>be: POST /posts/:id/comments
    be->>sec: (security) 校验登录态
    sec-->>be: (return) 通过
    be->>db: 写入 comment
    db-->>be: (return) ok
    be-->>fe: (return) 201 + comment json
    be-)trace: (async) 记录事件
    Note over be: 敏感词过滤失败走 alt 分支
```

Keep participant order fixed and time top-to-bottom. Label meaningful calls with protocol/action. Explicitly identify return/async/security semantics. Use Notes for important internal/external, existing/new, or placeholder/production boundaries.

## 3. Full project architecture

Use a flowchart for the map in `.scratch/architecture.md`.

```mermaid
flowchart TB
    subgraph FE["01 / 前端"]
        web["[frontend] Web App"]
        mobile["[frontend] App"]
    end
    subgraph BE["02 / 后端"]
        api["[backend] API 路由"]
        auth["[security] 鉴权中间件"]
        svc["[backend] 业务服务"]
    end
    subgraph DA["03 / 数据"]
        db[("[database] 数据库")]
        ext["[external] 第三方 API<br/>系统外"]
    end

    web -->|HTTP| api
    mobile -->|HTTP| api
    api --> auth --> svc
    svc --> db
    svc --> ext
```

Use `subgraph "NN / responsibility"` swimlanes such as 01/02/EX/04. Keep one horizontal main path; branches/dispatch extend vertically. Nodes contain type/name and optionally `|HTTP/SQL|` relationship labels. Aim for 6–12 main components; put external systems in a separate lane or mark them external.

## 4. Feature business workflow

Connect the Spec's named pages, features or operations from entry to outcome. Show meaningful decisions, failures and exits using the conditions described in the requirements. Record module impact separately in prose.

```mermaid
flowchart TD
    start([开始]) --> input[用户填写评论]
    input --> check{内容符合要求?}
    check -->|否| invalid[提示修改内容]
    invalid --> input
    check -->|是| publish[发布评论]
    publish --> result{发布成功?}
    result -->|是| visible[显示新评论]
    result -->|否| failed[显示失败原因]
    failed --> retry{用户选择重试?}
    retry -->|是| publish
    retry -->|否| done([结束])
    visible --> done
```

Use rounded start/end nodes, rectangular actions, diamonds for decisions, and edge labels for conditions/user choices. Use domain glossary terms rather than file/database/API dependencies as the main flow. Show only confirmed branches; do not invent login, validation, or retry merely because a template contains them. Mark unresolved paths. Distinguish user retry from automatic retry, give failure/cancellation clear destinations, and do not turn business loops into unconditional infinite cycles.

## 5. Cross-responsibility workflows

Use sequenceDiagram or flowchart+subgraph for responsibilities such as main session/child/user.

```mermaid
sequenceDiagram
    participant main as [主会话]
    participant sub as [子 agent]
    participant human as [人工]

    main->>sub: 分派 ticket
    sub-->>main: (return) TDD 报告
    main->>human: 核对 + 触发 /flow-simplify
    human-->>main: (return) 确认通过
    main->>main: 提交
```

Use one participant per responsibility, with a downward happy path. Put exceptions/rejection/retry in alt/else side paths rather than mixing them into the main flow.

## 6. General conventions

1. Semantics before alignment or appearance.
2. Business edges identify conditions/choices; call edges identify protocol/action/direction (`|HTTP|`, `(return)`, `(async)`), not an uninformative connection label.
3. One clear main path. Business branches use decisions and labeled solid edges; sequence branches use alt/else.
4. Match complexity: architecture flowchart+subgraph, feature flowchart, participant calls sequenceDiagram.
5. Use fenced mermaid so renderers recognize the source.
6. Treat diagrams as source and commit them with the relevant Spec/ticket when Git actions are authorized; review evolution through diffs.

For a manual request to animate an existing diagram, load the [step-by-step presentation guide](diagram-presentation.md) separately.
