# 阶段一：建立直觉与工程脚手架 (Phase 1 Requirements)

## 1. 阶段目标 (Phase Objective)
作为拥有 10 年经验的 Java 工程师，第一阶段的核心目标是**建立心理映射模型（Mental Model）**，即将深度学习的核心组件映射到熟悉的后端架构概念上，并跑通最基础的模型训练闭环。

## 2. Session 需求索引 (Session Requirements Index)
为了贯彻 Spec 的高内聚低耦合原则，阶段一的具体业务目标、代码级实现规范、以及各个任务的验收标准（DoD）已单独拆分为子 Spec 文件。

请按顺序点击以下链接，进入每个 Session 的专属需求文档执行任务：

- 🚀 **[Session 1.1: 环境与张量基础 (Tensor & AutoGrad)](phase1/1.1_tensor_and_autograd_req.md)**
  - 核心：掌握张量与 AOP 级自动求导机制。
- 🚀 **[Session 1.2: 线性回归与面向对象建模](phase1/1.2_linear_regression_oop_req.md)**
  - 核心：不依赖框架 API 手写底层模型迭代，以及使用 `nn.Module` 高级 API 像配置 Spring 容器一样组装模型。
- 🚀 **[Session 1.3: Softmax 回归与基础分类](phase1/1.3_softmax_classification_req.md)**
  - 核心：解除数据源耦合、处理多维图像数据流，并理解分类问题的核心评价指标交叉熵。

## 3. 阶段全局验收标准 (Phase Definition of Done)
除了每个独立 Session 内的验收标准外，当完成整个阶段一后，必须满足以下全局条件：
- [ ] 所有代码必须摆脱对 `d2l` 教学包的数据强依赖，改为生产级别的加载方式。
- [ ] 必须能够在没有高级 API 辅助的情况下，用纯数学矩阵操作默写出一个线性回归的前向和反向过程。