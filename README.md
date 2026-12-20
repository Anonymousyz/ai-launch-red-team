# AI 上线否决卡（ai-launch-red-team）

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Skill](https://img.shields.io/badge/type-agent%20skill-blue)
![Platforms](https://img.shields.io/badge/Cursor%20%C2%B7%20Codex%20%C2%B7%20Antigravity-supported-lightgrey)

[English](README.en.md)

项目状态、适用边界与反馈方式见 [STATUS.md](STATUS.md)。

一个零代码的 Agent 技能：把“我们的 AI 准备上线了”的方案描述交给它，它按 **8 条一票否决 + 七个维度**当场做结构化红队审查，输出一张可以直接带进评审会的**上线否决卡**——哪条否决被触发、依据是方案里哪句原话、评审会上该追问什么。

适用于企业 AI 产品评审、**金融投研与合规审签**、政企辅助决策以及**多 Agent 自动化审批流**。它回答的问题只有一个：

> 演示跑通了。在它接触真实业务之前，还有哪些风险、责任和控制条件没说清楚？

## 30 秒安装（通用 Agent Skills）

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
用上线否决卡红队一下这个方案：
投研团队做了个投研 AI 简报助手，自动抓取公开研报和内部研究员纪要，
用先接入的外部云端 API 生成每日行业简报和个股估值提示，直接群发给
投资经理和销售团队；暂未接入权限隔离和引用回溯。
```

你会得到一张结构化否决卡：

- **一票否决扫描表**：8 条逐一判定【触发 / 存疑 / 未触发】，每条判定引用方案原话（或明确标“方案未提及”）；
- **七维快检**：业务价值、数据边界、质量评估、人工复核、日志审计、运维成本、组织采纳，逐项标【已答 / 含糊 / 缺失】；
- **追问清单**：按风险排序、能直接带进评审会的具体问题；
- **红队建议**：先补哪些控制条件才有资格谈试点或上线。

完整输出见 [examples/04-investment-research-ai.md](examples/04-investment-research-ai.md)。

## 评审逻辑

```mermaid
flowchart LR
    A["上线方案描述"] --> B["8 条一票否决扫描<br/><i>逐条引用原文判定</i>"]
    B --> C["七维快检<br/><i>已答 / 含糊 / 缺失</i>"]
    C --> D["上线否决卡<br/><i>判定 + 追问 + 建议</i>"]
    D -- "有否决触发" --> E["先解决否决项<br/>再讨论试点范围"]
    D -- "无否决，缺口少" --> F["配套 r2d 整理上会决策包<br/>配套 quality-ai-writing 审校文稿"]
```

8 条否决聚焦企业级高后果部署的真实失误：未经授权使用数据、敏感数据进入未批准的模型、高风险决策无人工复核、无日志或不可追溯、无差错处理或回滚负责人、输出质量无法评估、成本失控、演示冒充生产就绪。面对 Agent 与金融/政企场景时，重点加查**最小权限、工具调用确认阈值、引用回溯与跨地域合规条款**。

## 五个虚构示例

| 示例 | 场景 | 演示什么 |
|---|---|---|
| [01 客服退款 Agent](examples/01-refund-agent.md) | 客户服务 | 资金动作无人复核、无回滚负责人 |
| [02 内部知识库助手](examples/02-kb-assistant.md) | 企业内部知识 | 敏感数据流向未批准模型、授权与日志缺失 |
| [03 合同条款初筛](examples/03-controlled-pilot.md) | 法务辅助受控试点 | 无否决触发的干净方案长什么样，以及仍需补的三件事 |
| [04 投研 AI 简报助手](examples/04-investment-research-ai.md) | 金融投研与合规 | 内部纪要送外部 API、未复核无溯源直接群发估值提示 |
| [05 企业多 Agent 审批流](examples/05-multi-agent-approval.md) | 多 Agent 自动化 | 共享管理员高权限、自动打款/发中选通知、预算无熔断 |

## 它不做什么与配套工具

- **不核实事实**：方案写“有日志”只记为“声称有日志”，并在追问清单里要求提供证据。
- **不打分、不批准上线**：它给出的是结构性缺口和追问，不替代安全、合规、法务或人工决策审查。

| 你接下来需要 | 配套仓库 |
|---|---|
| 把评估缺口和备选方案整理成可上会拍板的决策包 | [research-to-decision-toolkit](https://github.com/Anonymousyz/research-to-decision-toolkit) |
| 在署名前用“三线分审”审查方案与评审意见本身的证据和逻辑 | [quality-ai-writing](https://github.com/Anonymousyz/quality-ai-writing) |

## 本地校验与许可证

```bash
python scripts/verify_public_docs.py
```

MIT，见 [LICENSE](LICENSE)。全部示例均为虚构，不含任何真实客户、雇主或运营数据。
