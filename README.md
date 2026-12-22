##  1， agent循环
"One loop & Bash is all you need" — 一个工具 + 一个循环 = 一个 Agent。

 Harness 层: 循环 — 模型与真实世界的第一道连接。

 模型负责决策（要不要调工具、调哪个），harness 负责执行（调了就跑、结果喂回去）。

 ## 2, 工具使用
 加一个工具, 只加一个 handler" — 循环不用动, 新工具注册进 dispatch map 就行。

Harness 层: 工具分发 — 扩展模型能触达的边界。

## 3, 权限控制
"工具执行前先做权限判断" — 权限管线决定哪些操作需要审批。

Harness 层: 权限 — 在工具执行前加一道门。

## 4， hooks
"挂在循环上, 不写进循环里" — hook 在工具执行前后注入扩展逻辑。

Harness 层: hook — 扩展点不侵入循环。

## 5， todowrite
没有计划的 Agent，做着做着就偏了
"没有计划的 agent 走哪算哪" — 先列步骤再动手，长任务更不容易漏项。

Harness 层: 规划 — 让 Agent 在动手之前先想清楚。

## 6， Subagent
"大任务拆小, 每个小任务干净的上下文" — Subagent 用独立 messages[], 不污染主对话。

Harness 层: 子 Agent — 上下文隔离, 注意力不漂移。

这个时候的子agent，只是开启了一个全新的上下文，并不能代表可以同时工作，代码执行方式依然是同步的执行的，一个子agent执行完成之后，才能开始下一个子agent。

## 7，技能加载
"用到时再加载, 别全塞 prompt 里" — 通过 tool_result 注入, 不塞 system prompt。

Harness 层: 知识 — 按需加载, 不堆满上下文。