# AI 上线否决卡（ai-launch-red-team）

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Version](https://img.shields.io/badge/version-v1.0.0-blue)
![Platforms](https://img.shields.io/badge/Cursor%20%C2%B7%20Codex%20%C2%B7%20Antigravity-supported-lightgrey)

[English](README.en.md)

项目状态、适用边界与反馈方式见 [STATUS.md](STATUS.md)。

面向拟上线 AI 方案的公开风险核查表与纯文本审阅技能（Agent Skill）。用户提交方案说明后，技能按 **8 条一票否决红线与 7 维快检**逐项核查，输出结构化的**上线否决卡**，列明触发项、原文依据与评审追问清单。

适用于企业 AI 产品准入评审、**金融投研与高监管业务合规审签**、政企辅助决策以及**多 Agent 自动化审批流**，集中排查一个问题：

> 演示已通过后，在方案接入真实业务之前，还有哪些风险、责任和控制条件尚未明确？

## 安装方法（通用 Agent Skills）

将本仓库复制到所用工具对应的 skills 目录（Windows 把 `~` 换成 `%USERPROFILE%`）：

```bash
# Cursor
git clone https://github.com/Anonymousyz/ai-launch-red-team.git ~/.cursor/skills/ai-launch-red-team

# Codex
git clone https://github.com/Anonymousyz/ai-launch-red-team.git ~/.codex/skills/ai-launch-red-team

# Antigravity
git clone https://github.com/Anonymousyz/ai-launch-red-team.git ~/.gemini/antigravity/skills/ai-launch-red-team
```

也可以直接下载 ZIP，把文件夹放入对应的 skills 目录。

## 怎么用

安装后直接粘贴待评审的方案描述，例如：

```text
用上线否决卡对以下方案开展红队审查：
投研团队做了个投研 AI 简报助手，自动抓取公开研报和内部研究员纪要，
接入外部云端 API 生成每日行业简报和个股估值提示，直接群发给
投资经理和销售团队；暂未接入权限隔离和引用回溯。
```

你会得到一张结构化否决卡：

- **一票否决扫描表**：8 条逐一判定【触发 / 存疑 / 未触发】，每条判定引用方案原话（或明确标“方案未提及”）；
- **7 维快检**：业务价值、数据边界、质量评估、人工复核、日志审计、运维成本、组织采纳，逐项标【已答 / 含糊 / 缺失】；
- **追问清单**：按风险排序、能直接带进评审会的具体问题；
- **红队建议**：先补哪些控制条件才有资格谈试点或上线。

完整输出见 [examples/04-investment-research-ai.md](examples/04-investment-research-ai.md)。

## 评审逻辑

```mermaid
flowchart LR
    A["上线方案描述"] --> B["8 条一票否决扫描<br/><i>逐条引用原文判定</i>"]
    B --> C["7 维快检<br/><i>已答 / 含糊 / 缺失</i>"]
    C --> D["上线否决卡<br/><i>判定 + 追问 + 建议</i>"]
    D -- "有否决触发" --> E["先解决否决项<br/>再讨论试点范围"]
    D -- "无否决，缺口少" --> F["配套 r2d 整理上会决策包<br/>配套 quality-ai-writing 审校文稿"]
```

8 条否决聚焦企业级高后果部署的真实失误：未经授权使用数据、敏感数据进入未批准的模型、高风险决策无人工复核、无日志或不可追溯、无差错处理或回滚负责人、输出质量无法评估、成本失控、演示冒充生产就绪。面对 Agent 与金融/政企场景时，重点加查**最小权限、工具调用确认阈值、引用回溯与跨地域合规条款**。

## 与主流治理标准及高风险管控要点的对应参考

下表说明 8 条否决红线在主流管理体系与风险框架中对应的关注环节（仅作评审视角对照，不构成体系认证、法律意见或合规放行结论）：

| 否决红线 | `GB/T 45081—2024`（`ISO/IEC 42001:2023`）关注点 | `NIST AI RMF 1.0` / `OWASP LLM` 关注点 | 金融与政企高后果场景核查焦点 |
| --- | --- | --- | --- |
| **#1 未经授权使用数据** | 附录 B.7 AI 系统数据（数据来源与权利合规） | `MAP 2.3` / 数据供应链治理 | 外部研报、行业数据采购授权范围与禁止训练/外发清单 |
| **#2 敏感数据进入未批准的模型** | 附录 B.7 数据处理与第三方控制 | `MANAGE 2.2` / `LLM02` 敏感信息披露 | 内部纪要、客户隐私与监管数据不出域、外部 API 审批边界 |
| **#3 高风险决策无人工复核** | 附录 B.9 AI 系统人类监督（Human oversight） | `GOVERN 3.2` / `LLM06` 过度代理权限 | 资金划拨、估值/风控结论外发、审批状态变更的人工确认阈值 |
| **#4 无日志或不可追溯** | 附录 B.6 事件记录与可追溯性 | `MEASURE 2.8` / 审计可重现性 | 模型版本、提示词、检索源、参数及发起/复核/批准人留痕 |
| **#5 无差错处理或回滚负责人** | 第 8 章运行控制与附录 B.6 停用回退 | `MANAGE 2.4` / 应急降级与停用机制 | 具名第一响应岗位、停用自动执行步骤、回退人工流程与时限 |
| **#6 输出质量无法评估** | 附录 B.6 AI 系统验证与确认 | `MEASURE 1.1` & `2.5` / 有效性验证 | 含口径冲突、过期材料与越权诱导的反例评测集及退化监测 |
| **#7 成本失控** | 资源配置与运行监测 | `MANAGE 4.1` / `LLM10` 无界消耗 | 多轮检索与多 Agent 循环调用的单次上限、预算告警与熔断开关 |
| **#8 演示冒充生产就绪** | 部署前运行环境准入评审 | `MAP 1.6` & `MEASURE 2.6` / 生产差距评估 | 区分干净演示样本与真实并发、噪声、角色权限隔离及验收门禁 |

## 5 个虚构示例

| 示例 | 场景 | 演示重点 |
|---|---|---|
| [01 客服退款 Agent](examples/01-refund-agent.md) | 客户服务 | 资金动作无人复核、无回滚负责人 |
| [02 内部知识库助手](examples/02-kb-assistant.md) | 企业内部知识 | 敏感数据流向未批准模型、授权与日志缺失 |
| [03 合同条款初筛](examples/03-controlled-pilot.md) | 法务辅助受控试点 | 无否决触发的试点方案示例，以及仍需补充的 3 项条件 |
| [04 投研 AI 简报助手](examples/04-investment-research-ai.md) | 金融投研与合规 | 内部纪要送外部 API、未复核无溯源直接群发估值提示 |
| [05 企业多 Agent 审批流](examples/05-multi-agent-approval.md) | 多 Agent 自动化 | 共享管理员高权限、自动打款/发中选通知、预算无熔断 |

## 它不做什么与配套工具

- **不核实事实**：方案写“有日志”只记为“声称有日志”，并在追问清单里要求提供证据。
- **不打分、不批准上线**：它给出的是结构性缺口和追问，不替代安全、合规、法务或人工决策审查。

| 你接下来需要 | 配套仓库 |
|---|---|
| 查找评测框架、安全扫描与监管参考工具 | [awesome-ai-production-readiness](https://github.com/Anonymousyz/awesome-ai-production-readiness) |
| 将评估缺口和备选方案整理为可供审议决策的简报 | [research-to-decision-toolkit](https://github.com/Anonymousyz/research-to-decision-toolkit) |
| 在署名前用“三线分审”审查方案与评审意见本身的证据和逻辑 | [quality-ai-writing](https://github.com/Anonymousyz/quality-ai-writing) |

## 本地校验与许可证

```bash
python scripts/verify_public_docs.py
```

MIT，见 [LICENSE](LICENSE)。变更记录见 [CHANGELOG.md](CHANGELOG.md)。示例均为虚构场景，不含任何客户、雇主或真实业务数据。
