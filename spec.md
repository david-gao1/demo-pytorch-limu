# PyTorch 深度学习实战项目规范 (Project Specification)

## 1. 项目背景与目标及全局计划管理 (Background, Objective & Master Plan)
本项目旨在基于《动手学深度学习》(d2l) 一书，为拥有10年Java开发经验的工程师提供一个系统化、工程化的 PyTorch 学习路径。
核心目标是：将深度学习理论映射为成熟的软件工程概念，通过“自顶向下 (Top-Down)”的策略，快速建立直觉并输出可运行的代码。

**【核心原则：Spec 驱动的全局计划管理】**
`spec.md` 是本项目的最高宪法和全局目标的**唯一真相来源（Single Source of Truth, SSOT）**。
- 所有的学习阶段划分、里程碑定义，均由本 Spec 统筹。
- 下游的 `tasks.md`（任务追踪）、`checklist.md`（验收标准）以及各阶段的具体需求文档（如 `docs/phase1_requirements.md`）都是本 Spec 的具象化延伸。
- 任何脱离 Spec 既定目标的代码编写和实验，均视为偏离航线。必须先通过讨论修改 Spec 后，方可执行对应的代码或学习任务。

## 2. 学习方法论 (Methodology)
严格遵循 **Motivation -> Mechanism -> Operation -> Verification** 的学习闭环，抵制死记硬背。
- **Motivation (动机)**: 明确当前技术的工程价值与业务场景。
- **Mechanism (机制)**: 用 Java/后端架构的概念进行直觉类比（如：模型 -> Service，优化器 -> 反馈控制回路）。
- **Operation (操作)**: 直接编写可运行的 Python 代码，拒绝伪代码。
- **Verification (验证)**: 验证结果，复盘踩坑记录，沉淀工程启发。

## 3. 架构设计与目录规范 (Architecture & Directory Structure)
- `docs/`: 存放所有项目文档、学习计划及每次学习的 Session 记录。
- `src/d2l_pt/`: 核心源码区，按模块或 Session 存放可复用的模型与训练代码。
- `notebooks/`: Jupyter Notebook 草稿区，用于快速验证 API 和可视化。
- `scripts/`: 运维与环境脚本（如环境检查、数据下载）。
- `tests/`: 单元测试区，用于验证模型的输入输出维度（Shape）等。

## 4. Session 模板规范 (Session Template)
每次学习必须基于 `docs/session_template.md` 创建独立文档，记录学习过程，并保存到 `docs/sessions/` 目录下。

## 5. 项目交付物与阶段需求 (Deliverables & Requirements)
- **阶段需求管理**: 针对 `tasks.md` 中的每个大阶段，都会在 `docs/` 下维护对应的详细需求文档（如 `docs/phase1_requirements.md`），明确该阶段的概念映射、Session 交付物及验收标准（DoD）。
- 完善的个人 AI 代码库（涵盖 CNN、RNN、Transformer 等主流架构）。
- 记录每次学习感悟与“避坑指南”的 Session 文档集。
- 可运行在 CPU/GPU 上的本地验证脚本。