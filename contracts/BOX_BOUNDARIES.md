# 跨 Box 解耦边界与单点职责规约

## 1. 权威、适用范围与强制读取

本规约依据研究者 `2026-11-05T20:10:05.530+08:00` 指令建立，是
A0/A1/A2/A4 在设计、派工、施工、集成与审核前**必须读取并逐项核对**的边界文件，
与 `contracts/RESEARCH_RULES.md`、`contracts/AGENT_REPORT.md` 配套执行。
下文是必须满足的工程契约，**不是对当前运行时代码已全部达标的声明**。
本次交付仅维护规约、团队入口和策略测试，不修改 GameAgent 运行时代码。

- 每个被修改的 Box 由独立 A2 负责，只修改分派所有权范围内的文件；Client、
  Entrypoints、Contracts 也必须明确单独的责任归属，不能成为共享杂物区。
- 派工必须提供选定源码根目录、Box/文件清单、消费和产出的 DTO/Port、
  Pre/Post-conditions、验证方式及跨 Box 依赖。独立上下文中的 Agent 也必须自行读取本文件。
- 必须验证鲁棒性、复用、现代规范、无硬编码、无死路径；忽略并彻底删除废弃死代码，
  不保留新旧并行路径来迎合旧测试。保留有效测试语义、数据、种子、成功标准和历史证据。
- 这些是既定边界和工程验收要求，不新增 A4 例行审批门槛，也不授权恢复历史运行。

## 2. 双冻结代码契约锚点（Contracts）

下表 `GameAgent/` 是选定实现源码根的逻辑名称，其后 `agent/...` 才是根内相对路径。
通过 `config/projects.json` 与当前交接定位源码；不要把稳定项目根误当作当前选定工作树。

| 冻结文件 | SHA256 |
| --- | --- |
| `GameAgent/agent/contracts/module_boundaries.py` | `9503d5086e1919700d9583c7c3fe2297199809d9a65e141a9ef9b343123b3f63` |
| `GameAgent/agent/contracts/intent_runtime_v2.py` | `5f61be2c17c61c2ea8d18bdd4aec9cf5300778c0e83ffaa263adcd6d55e1eaf9` |

**唯一权威职责**：定义跨 Box 的不可变值、DTO 验证、Port 协议和所有权，
不承接游戏策略、物理执行或运行时私有状态。`agent/contracts/` 归 Contracts，
不是任意 Box 的可编辑依赖。

**Pre**：施工/审核前核对选定源码树的双 SHA256、schema/capability 注册与 DTO 类型。
**Post**：跨界值经既有 DTO、schema 校验和冻结/脱离可变引用；拒绝必须带真实原因。
任何 Box **严禁私自修改上述两个文件**，严禁绕过 DTO 校验、猴子补丁或用 `dict`
黑盒夹带私货。协议明定的 `FrozenObject`/JSON 字段可以使用，但必须按对应公开
schema 校验；JSON 序列化不是跨界私有状态通道。

V2 路径只以 `intent_runtime_v2.py::V2_BOX_FILE_OWNERSHIP` 为所有权基准，
**取代而非合并** V1 的 `BOX_FILE_OWNERSHIP`。V2 显式复用的 V1 证据/租约值仍有效，
不代表允许保留另一套执行链。尤其 `async_tools.py` 归 Box 4，
`context_budget.py` 归 Client，不能再按 V1 分派。
本次研究者明确补充 `agent/runtime_engine/travel.py` 归 Box 3；
它未列入冻结 V2 表，记录于本文但不得为补表修改冻结文件。

依据研究者 `2026-11-06T10:57:02.723+08:00` 指令（“自行裁决合适的归属然后禁止再动”），
裁决并冻结其余未列模块与遗留清理文件的单点归属如下（不修改双冻结代码锚点）：

- Box 1 补充：`agent/runtime_engine/player_details.py`、`agent/runtime_engine/veloren_controller.py`；
- Box 3 补充：`agent/runtime_engine/orchestration/`（`task_context.py`、`tool_services.py`）、`agent/decision_provider.py`、`agent/runtime_engine/runner_lifecycle.py`，以及待删除遗留文件 `agent/runtime_engine/combat.py`、`agent/runtime_engine/runner_execution_legacy.py`；
- Box 5 补充：`agent/runtime_engine/operation_migration.py`；
- Client 补充：`agent/runtime_engine/recording_provider.py`；
- Entrypoints 补充：`pyproject.toml`、`tools/benchmark_preflight.py`、`tools/runner_configuration.py`、`tools/run_veloren_agent.py`。

本次补充后，`contracts/BOX_BOUNDARIES.md` 严格冻结，禁止再次修改。

若发现其他未列文件、哈希不符或 DTO 无法表达需求，报告精确矛盾并交 A0 协调；
涉及契约变更由研究者决定，禁止自行扩权、改锚点或建旁路。

## 3. 精确文件所有权

表中路径相对于选定的 GameAgent 源码根；目录尾部 `/` 表示该目录下文件，
未列文件不自动归相邻 Box，必须先明确归属。下列覆盖冻结 V2 表及上文显式补充项。

| 单点所有者 | 文件归属 |
| --- | --- |
| Box 1 — `observation_and_evidence` | `agent/runtime_engine/observation_broker.py`、`agent/runtime_engine/player_port.py`、`agent/runtime_engine/x11_visual_port.py`、`agent/media.py`、`agent/runtime_engine/player_details.py`、`agent/runtime_engine/veloren_controller.py` |
| Box 2 — `memory_and_context_projection` | `agent/runtime_engine/executive_view.py`、`agent/runtime_engine/continuity_projection.py`、`agent/runtime_engine/session_context.py`、`agent/memory/`（含 `memory_manager.py`） |
| Box 3 — `brain_jev_orchestration` | `agent/runtime_engine/async_session.py`、`agent/runtime_engine/autonomy.py`、`agent/runtime_engine/executive_notifications.py`、`agent/runtime_engine/travel.py`、`agent/runtime_engine/graph_engine/`、`agent/runtime_engine/stage_policy.py`、`agent/runtime_engine/session_stage_admission.py`、`agent/runtime_engine/public_admission.py`、`agent/fast_decision.py`、`agent/jev_decision.py`、`agent/runtime_engine/orchestration/`（`task_context.py`、`tool_services.py`）、`agent/decision_provider.py`、`agent/runtime_engine/runner_lifecycle.py`、`agent/runtime_engine/combat.py`（待删除遗留文件）、`agent/runtime_engine/runner_execution_legacy.py`（待删除遗留文件） |
| Box 4 — `skill_and_tool_lifecycle` | `agent/runtime_engine/async_tools.py`、`agent/tools/tool_manager.py`、`agent/tools/execution_contracts.py`、`agent/tools/registry.py`、`agent/skills/` |
| Box 5 — `motor_and_actuator_execution` | `agent/runtime_engine/public_motor.py`、`agent/runtime_engine/async_actions.py`、`agent/runtime_engine/operations.py`、`agent/runtime_engine/operation_migration.py` |
| Box 6 — `evolution_and_consolidation` | `agent/evolution/`（含 `effects.py`、`consolidator.py`、`store.py`） |
| Client | `agent/llm_client/context_budget.py`、`agent/llm_client/github_copilot_client.py`、`agent/llm_client/base_client.py`、`agent/llm_client/tool_types.py`、`agent/llm_client/get_llm_client.py`、`agent/runtime_engine/recording_provider.py` |
| Entrypoints（V2 表中的 `a0`，由 A0 协调分派） | `tools/run_livequest_player.py`、`tools/run_benchmark_player.py`、`tools/live_play.py`、`pyproject.toml`、`tools/benchmark_preflight.py`、`tools/runner_configuration.py`、`tools/run_veloren_agent.py` |
| Contracts | `agent/contracts/`；本控制仓库的 `contracts/BOX_BOUNDARIES.md` 维护可读边界，不取代冻结 DTO 定义 |

## 4. Box 1 — observation_and_evidence

**唯一职责**：读取公共观察与保留视觉证据（`observe/inspect`），通过
`submit_physical` 传输由 `OwnedLease` 授权的底层命令。全会话只能有**唯一
`ObservationBroker` 实例**，由组合根注入 Port 和 Session；严禁各建一个 Broker。
Box 1 是传输/采样者，不是绕开 Box 5 的第二个物理输入决策写入者。

**Pre / 输入**：`ObservationQuery` 指定新鲜度、操作 fence 和等待条件；
`inspect` 使用保留的帧/ROI；`PrimitiveCommand` 已通过公开 schema 校验，
`submit_physical` 仅接收 Box 5 持有的有效 `OwnedLease`。

**Post / 输出与单点保证**：

- 观察返回带序列、来源、时钟和操作关联的 `ObservationPacket`；检查返回
  `MediaBlob` 或明确不可用，不拿旧图冒充新图。
- 对任何实际动作批（按键、点击、光标移动、视角转动、`wait`），必须在整批
  **包括内部 `wait(ms)` 完成之后**采集动作后新帧，同步发布到唯一 Broker，
  并在 `PhysicalReceipt.visual_pair.after_frame` 返回非空帧，
  满足 `after_frame.sequence > before_frame.sequence`。
- 无法取得动作后帧时必须明确报告未满足后置条件，保留已执行动作的不确定性，
  不能报告完整成功、伪造新序列或把已下发效果说成未下发。

**红线**：严禁跳过动作后截图，要求 Box 3/Box 5 自行补拍来“修好”本层回执；
不得把观察 Port 暴露成 Brain 的物理写入旁路。

## 5. Box 2 — memory_and_context_projection

**唯一职责**：玩家工作便签本（Working Notebook）、长期记忆（`MemoryManager`）、
回合摘要（`TurnDigest`）及 Brain/Jev 的高信噪比投影；
通过 `project_runtime`、`project_receipt`、`reduce_request` 提供语义视图。
Client 的 wire 核算不归此层；Client 可调用此层的语义归约 Port。

**Pre / 输入**：带同一 `Scope` 的 `RuntimeSnapshot`、`ActionReceipt`、
`SemanticOutcome`、`NotebookEdit` 和不可变 `LLMRequest`；
便签编辑附 occurrence、观察来源，时间值明确所属时钟域。

**Post / 输出与单点保证**：

1. `reduce_working_notebook_state` 是全系统**唯一便签归约器**。
   无论输入 `upsert` 字典还是单行字符串 `note`
   （来自 `CallPlayerToolSkill.player_memory`），有效非空笔记都必须持久化写入
   `accepted_entries`，使 `active_keys >= 1`；后续每轮
   `FRESH EXECUTIVE CONTEXT["notebook"]` 必须可见且非空，不因滑动窗口压缩丢失。
   显式删除按编辑契约执行；空输入不伪造笔记，持久化失败必须如实报告。
2. 面向 Jev 的 `request.state` 中，可展开的图片 `asset_id` UUID
   **最多仅出现于 `current_frame_image` 与 `previous_frame_image` 两处（<= 2 次）**；
   其余位置一律只保留 `frame_id` / `sha256`，防止重复展开撑爆 32k 上下文。
3. `age_ms` 严格同域计算：单调时钟减单调时钟、Unix 墙钟减墙钟；
   不允许混减后钳成零来掩盖时钟错误。
4. 返回 `ModelView`、`NotebookView` 或归约后的 `LLMRequest`，保留目标、笔记、
   当前观察和真实回执语义；不通过摘要把 `unknown` 升格为 `verified`。

**红线**：禁止在 `async_session.py` 另写影子便签字典/归约器；
Box 3 只保存/消费本层产物，Client 不复制本层记忆业务规则。

## 6. Box 3 — brain_jev_orchestration

**唯一职责**：持久战略意图（Persistent Strategic Intent）的生命周期和调度；
协调 Jev 的 `_run_executive_loop`、Brain 的 `_reason_loop` 与反馈，
允许推理和无冲突执行重叠，不自行实现 Port、便签归约或物理执行。

**Pre / 输入**：主机绑定的 `Scope`、带 expected revision 的 `IntentCommand`、
`ObservationPacket`、`ActuatorSnapshot`、`ActionReceipt`、`CompletionRequest`；
不得把宿主权限字段交给模型自行构造。

**Post / 输出与单点保证**：

1. **战略意图持久不灭**：Brain 直接动作（`CallPlayerToolSkill`）、
   Jev `release` 停步或局部 `visual_stall_brake` 均不得清空 `self.stage`
   或销毁活跃 `Intent`。只有显式 `cancel` 或任务终局 `terminated` 才关闭 Intent；
   显式 `patch/replace` 按冻结 reducer 更新/归档，不等同于局部停步销毁任务。
2. **动作后观察同步**：含物理动作的工具调用完成后，下一轮 Brain 推理前，
   `self.observation` 必须已同步该动作完成后的最新帧，
   `sequence > before_frame.sequence`，并关联对应操作。
   消费 Box 1 已发布的帧；缺失时报告 Box 1 违约并等待有效观察，
   不以旧帧启动下一轮，也不接管 Box 1 截图职责。
3. **循环级故障隔离**：`_run_executive_loop`、`feedback`、
   `_reason_loop`（包括初始化召回）捕获、记录并隔离单步
   `ObservationTimeout`、`TimeoutError`、`BoundaryRefusal` 等可恢复运行异常，
   按真实状态等待/重取上下文；不得逃逸炸毁 `asyncio.TaskGroup()`。
   `CancelledError` 必须原样上抛，不吞取消；真实编程错误不得伪装成正常成功。
4. **终局核验单一委托**：`_request_completion` 统一委托
   `Box6.verify_completion`（`Box6EvolutionPort.verify_completion`），
   `autonomy.py` 不维护第二套核验逻辑。当 `release_confirmed=True`
   且无公开测量违例，纯视觉/文本条件的
   `verdict="unknown", status="terminated"` 正常触发 `mission_completed` 退出；
   终止不意味着已证实任务成功，不得把 `unknown` 改写为 `true`。
5. 过期 revision/决策及迟到回执不得覆盖新 Intent；真实已发生效果仍需结算归档。

**红线**：不得将便签、输入释放、观察采集或终局判断复制到 Session 里兜底；
不得以停止战术动作隐式取消战略意图。

## 7. Box 4 — skill_and_tool_lifecycle

**唯一职责**：工具/技能注册、编译、生命周期及 Jev 紧凑局部候选。
Brain 默认只暴露收敛的 **6 个核心工具**：
`PublishStagePlanSkill`、`CallPlayerToolSkill`、`ReadPlayerToolSkill`、
`InspectVisualRegionSkill`、`RememberExperienceSkill`、`CompleteMissionSkill`。
`compile_action` 生成声明式计划，不执行物理 I/O。

**Pre / 输入**：公开工具名和经 schema 校验的参数、`DecisionBasis`、
`ObservationPacket`、Intent、执行器快照及版本化 `CapabilityRef`；
候选必须符合当前能力、权限与通道借用状态。

**Post / 输出与单点保证**：

1. `player_memory` **仅在 `CallPlayerToolSkill` 单点声明**并交 Box 2 归约；
   禁止在 Box 3 的 `graph_engine/workflow.py` 将它复制到全部工具。
2. `tactical_candidates` 使用确定性简短键名，不拼 32 位随机 UUID；
   **总候选 JSON < 8KB**；直接复用 Box 5 的 `infer_write_set` 通道名与判定，
   过滤被借用通道，不另写一份通道推断表。
3. `execute_skill` 必须先将技能子步骤编译为 `InputStep` 计划，再交 Box 5
   执行；返回其真实 `ActionReceipt`，不能用函数调用成功冒充物理效果。

**红线**：技能不能直连游戏、调用 `submit_physical` 或绕过 Box 5；
不能复制仲裁器、完成核验或 Notebook 状态。默认 6 工具不是整局调用次数配额。

## 8. Box 5 — motor_and_actuator_execution

**唯一职责**：`ScopedBorrowActuator` 是全系统**唯一底层物理输入写入者**，
负责权限/租约、冲突通道仲裁、原子执行、释放、迟到结算及清理。
唯一写入者指逻辑所有权；实际底层传输仅委托 Box 1。
`infer_write_set` 是通道推断的唯一权威，供 Box 4 直接复用。

**Pre / 输入**：有效 `ActionPlan`/`InputStep`、最新 authority、scope、
Intent/policy revision、能力和 `OwnedLease`；下发前验证决策未过期，
并区分冲突和无冲突借用通道。

**Post / 输出与单点保证**：

1. 将 ActionPlan.steps 编译为包含精确输入差量（先 mouse_move_to 后 mouse_down）和真实 {"name": "wait", "arguments": {"milliseconds": step.ms}} 的单次原子 game_action 命令批次，交 Box 1 submit_physical：对非持久输入在批末执行配对 key_up/mouse_up，而仅将终态 ms=0、release=False 且经能力与权限校验可持续的 keys/buttons 按通道保留至显式释放、通道替换或安全撤销，且所有释放与清理均覆盖键盘和鼠标并受对应 scope/租约约束。禁止拆成多次不含 wait 的调用，再在外部空 sleep 假装动作持续时间。
2. 传输超时按 **`sum(step.ms) + 传输余量`** 动态计算；
   余量来自明确配置/传输契约，不是脆弱魔数。对迟到回执绑定自动配对释放，
   秒级延迟或取消下仍必须完成零卡键清理，并据实际证据返回
   `cleanup_confirmed=True`；尚未确认时如实返回未确认并继续有主清理，
   严禁提前伪报清理成功。
3. 局部借用（如仅 `look_direction`）不得无故切断正在运行的无冲突通道
   （如 `movement`）；释放只作用于相应 scope/租约，不松掉别人的新输入。
4. 输出 `ActionReceipt` / `ActuatorSnapshot`，准确报告 held inputs、
   affected channels、操作关联和 settlement。可能已下发后只能报告
   `partial/unknown` 等真实状态，不能变成可重放的“未下发拒绝”；
   取消不等于撤销已发生效果，不盲目重放动作。

**红线**：Box 3/Box 4 不得另建物理写入者，Box 1 不代做战术仲裁；
Box 5 不要求上层自行松键、补 `wait` 或补截图来掩盖本层违约。

## 9. Box 6 — evolution_and_consolidation

**唯一职责**：`record_effect` 事实效果归档、`verify_completion` 三值终局核验、
跨局技能存储/加载/巩固。终局判断只在此层实现，其他层仅委托和消费。

**Pre / 输入**：真实 `ActionReceipt`、动作前后 `ObservationPacket`、
当前 Intent/criteria、`VisualAnchor`、`ActuatorSnapshot` 和 `SkillPackage`；
观察缺失或不相关必须显式保留，不能推造证据。

**Post / 输出与单点保证**：

- 严格区分 `model_reported / input_accepted / correlated_observation / verified`；
  形成 `SemanticOutcome`、`CompletionCheck` 与带证据/经验状态的技能记录。
- 三值 `verdict` 为 `true/false/unknown`，释放状态与任务真实性分别报告。
  `release_confirmed=True` 且无公开测量违例时，纯视觉/文本条件允许
  `verdict="unknown", status="terminated"`；画面光影微动（`low_change`）
  不能阻止已确认松键的任务进入 `terminated`。
- 未确认释放或公开测量存在违例时，不能借上述规则伪造完成/安全状态；
  技能持久化成功也不意味着技能效果已验证。

**红线**：不得因模型自述、传输接受或弱视觉变化把效果升级为 verified；
不得将核验职责踢给 `autonomy.py` 或另建隐式成功判据。

## 10. Client — 全请求预算、历史与 HTTP 传输

**唯一职责**：最终请求编码、全请求 Token 核算（文本、工具 schema、图片、
推理重放、framing 与输出预留）、滑动窗口及旧历史胶囊按配额裁剪、
HTTP 传输和认证。Box 2 管语义投影，Client 管最终 wire 账本；
两者通过公开 Port 协作，不维护两个互相矛盾的预算权威。

**Pre / 输入**：不可变 `LLMRequest`、明确的模型容量/预算配置、公开的投影 Port、
外部安全提供的认证材料；后台线程只接收独立快照。

**Post / 输出与单点保证**：

1. `asyncio.to_thread` 后台线程**严禁直接修改 `self.messages`**；
   只在事件循环主线程、调用未取消且仍属当前历史版本时原子提交完整回合。
   迟到结果不得污染新历史或留下半个 tool turn。
2. 50 轮长跑应通过裁剪旧胶囊使可约请求稳定在 **<= 24k 估算 Token** 区间；
   对不可约单轮软超限只告警、不炸断游戏局。估算必须注明质量，
   软目标不等于真实模型容量；真实硬容量/服务端错误仍需如实处理。
   这是研究者指定的请求整形验收标准，不是整局/Agent 工作次数限额。
3. `_authenticate` 除认证头 `Authorization` 外保留 **5 个标准请求头**：
   `User-Agent`、`Editor-Version`、`Editor-Plugin-Version`、
   `Copilot-Integration-Id`、`X-GitHub-Api-Version`。
   版本值按既有传输契约维护，本文不复制硬编码版本或凭据。
4. 返回模型结果及 `WireAccounting`，网络失败/取消可归属、可诊断，
   不吞取消、不用线程残留提交掩盖失败。

**红线**：Client 不改战略 Intent、不执行游戏输入、不复制 Notebook reducer；
不得把所有软预算超限升级为硬异常，也不得泄露凭据或取消真实容量校验。

## 11. Entrypoints — 组合根与依赖注入

**唯一职责**：由 A0 协调的入口所有者负责配置、主机身份/Scope、生命周期及依赖组装，
不是第七个执行/策略 Box。A0 的协调所有权不改变其“不直接编辑实现代码”的角色规则。

**Pre / 输入**：当前授权任务、选定源码树/配置、冻结哈希、公开能力和 schema；
宿主安装验证器与 capability/schema 绑定，不允许消费者临时注册以逃过校验。

**Post / 输出与单点保证**：创建并注入全会话唯一 Broker、唯一 Box 5 执行器，
组装 Box 1–6/Client 的公开 Port、绑定 scope/版本/清理生命周期；
`Box1PhysicalPort` 仅注入 Box 5，Brain 只获得 Box 4 公开工具。
退出/取消沿已有生命周期确认释放并保留真实回执，不额外引入直连游戏的退出旁路。

**红线**：入口不得内联复制便签、动作执行、预算、核验逻辑；
不得为绕开 Box 交接建立“临时兼容 runner”或复活废弃执行链。

## 12. 跨 Box 交接、禁止踢皮球与验收

| 交接 | 生产者必须交付 | 消费者必须核对（不得重做生产者职责） |
| --- | --- | --- |
| Box 4 → Box 5 → Box 1 | 声明式 `ActionPlan` → 合法租约的原子命令批 | 校验 scope/revision、通道和 schema；Box 1 完成动作后采样 |
| Box 1 → Box 5 / Box 3 | 含新 `after_frame` 的 `PhysicalReceipt`、已同步 Broker | 结算真实效果；Box 3 更新 `self.observation` 后才能再推理 |
| Box 4 / Box 3 → Box 2 | 原始 Notebook 编辑/运行时与回执 DTO | 只调用唯一 reducer/投影，不建影子状态 |
| Box 3 → Box 6 → Box 3 | 完整终局输入 → 三值 `CompletionCheck` | Box 3 消费核验并处理终止，不重写判据 |
| Box 2 ↔ Client | 语义归约后的 `LLMRequest` ↔ wire 核算/额度 | 不丢工作笔记、不重复展开图片、不跨线程提交历史 |

- **生产者对其 Post-condition 单点负责，消费者对验证和使用负责**。
  不得把“消费者能补救”当作生产者跳过保证的理由；消费者也不能静默兜底、重复实现。
- 发现跨 Box 缺陷：提供真实输入/回执、失败后置条件、所有者文件和最小复现，
  交 A0 分派给该 Box 的独立 A2；本 Box 仅做契约允许的错误处理，不越界修别人文件。
  依赖未交付应明确阻塞项，不互相宣称责任属于对方。
- 对预期超时/争用显式隔离；对可能已下发的动作保留 partial/unknown、
  有主迟到结算和释放。禁止用裸 `except` 吞取消或掩盖真实错误。
- 验证必须包含相关边界条件：动作整批含 wait 后的新帧与 Broker 同步；
  秒级传输延迟、锁争用、取消/迟到释放及无冲突借用；
  便签跨压缩保留、Jev 图片引用次数、同域时钟；
  Intent 局部停步存活、各循环单步故障隔离、unknown 正常终止；
  50 轮 Client 请求整形和取消后的历史完整性。不能仅靠 0 ms 内存 mock 宣称鲁棒。
- A0 集成/A4 按既有触发条件审核时，必须核对实际 diff、冻结哈希、文件所有权、
  唯一实现与相关测试证据；报告注明未验证项，不把文档策略测试等同于运行时合规证明。
