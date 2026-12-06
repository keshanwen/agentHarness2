##  1， agent循环
"One loop & Bash is all you need" — 一个工具 + 一个循环 = 一个 Agent。

 Harness 层: 循环 — 模型与真实世界的第一道连接。

 模型负责决策（要不要调工具、调哪个），harness 负责执行（调了就跑、结果喂回去）。

 ## 2, 工具使用
 加一个工具, 只加一个 handler" — 循环不用动, 新工具注册进 dispatch map 就行。

Harness 层: 工具分发 — 扩展模型能触达的边界。