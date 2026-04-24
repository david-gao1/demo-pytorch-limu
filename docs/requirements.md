# 深度学习实战项目需求规范 (Requirements Specification)

## 1. 产品愿景 (Product Vision)
**打造属于资深后端工程师的“个人 AI 代码底座”与“架构师避坑指南”。**
本学习项目不仅仅是完成《动手学深度学习》的课后练习，而是将深度学习理论转化为一套高可用的、可直接复用的工程级脚手架代码。同时，记录并输出一份能够指导传统业务系统向 AI 系统转型的架构决策文档库。

## 2. 实体资产输出需求 (Functional Requirements)

### F-01: 核心模型资产库 (Core Model Library)
在 `src/d2l_pt/models/` 下输出一系列可即插即用的网络架构代码（继承自 `nn.Module`），每个模型应像微服务组件一样高内聚、低耦合。
- **图像识别服务组件**: 包含标准化的 LeNet、AlexNet、VGG、ResNet。
- **序列处理服务组件**: 包含文本情感分析、字符级语言模型（RNN、GRU、LSTM）。
- **注意力机制组件**: 包含自注意力模块与标准 Transformer 编码器/解码器。

### F-02: 训练与评估流水线 (Training & Evaluation Pipeline)
封装深度学习的生命周期，提供类似 Spring AOP 的统一调度管理逻辑。
- 封装统一的 `Trainer` 类，负责前向传播、损失计算、反向传播与参数更新。
- 封装 `Evaluator` 类，统一收集模型在验证集上的准确率（Accuracy）和损失（Loss）。
- 统一管理超参数（学习率、批量大小、Epoch 数）。

### F-03: 数据流管理 (Data Flow Management)
- 封装 `DataLoader`，实现批量数据的多线程异步加载（模拟高并发下的消息队列消费）。
- **数据源解耦**: 解除对教学库 `d2l` 下载数据的强依赖，直接使用 `torchvision.datasets` 或原生的 `torch.utils.data.Dataset` 进行标准化加载，贴近生产环境。
- 建立图像预处理（Data Augmentation）和文本序列化（Tokenization）的标准化流水线。

### F-04: 架构师避坑指南 (Architect's Pitfall Guide)
在 `docs/sessions/` 目录下输出不少于 20 份的结构化复盘文档，核心记录：
- 张量操作时的维度（Shape）变换血泪史。
- 显存溢出（OOM）的根本原因与排查路径。
- 模型欠拟合/过拟合时的系统级降级或正则化策略。

### F-05: 预训练与高级应用组件 (CV/NLP Advanced)
(后期重心) 提供针对复杂业务场景的实战组件：
- **CV 组件**: 提供目标检测（如提取图片中特定实体的边界框）和图像分割的脚手架。
- **NLP 组件**: 提供基于预训练模型（如 BERT）的特征提取和微调代码，用于复杂文本分类。

### F-06: 工程部署与上线 (Deployment Pipeline)
(后期重心) 填平算法研发与后端系统的鸿沟：
- 将训练好的模型转化为计算图中间表示 (ONNX/TorchScript)。
- 跑通在非 Python 栈（如 Java 生产环境）加载和预测的闭环。

## 3. 核心能力实现需求 (Non-Functional Requirements)

### NF-01: 代码可观测性 (Observability)
所有的核心计算过程都必须具有高可观测性：
- 必须显式注释并打印关键张量流转时的 `Shape`。
- **可视化与监控**: 集成 TensorBoard（或结构化的 JSON/CSV 日志），持续记录每个 Epoch 的 Loss 和 Accuracy 变化，提供系统级的图形化大盘，杜绝仅依赖终端输出。

### NF-02: 分布式与性能优化 (Performance & Scalability)
针对大模型训练进行性能调优设计：
- 实现数据加载的 I/O 异步化，消除 CPU/GPU 的数据传输瓶颈。
- 至少实现一次多 GPU 的数据并行（Data Parallelism）训练，理解水平扩展对训练吞吐量的提升。

### NF-03: 工程质量与可维护性 (Maintainability)
- 严格遵循 Python PEP8 规范。
- 使用 `typing` 提供类型提示，确保代码在 IDE 中具备良好的重构支持。
- 所有自定义网络层必须提供详细的 Docstring，解释输入和输出的业务含义及维度。

### NF-04: 工程验证 (Testing)
- 引入 **Shape 断言测试**: 对于所有的核心模型层，必须使用 `pytest` 编写单元测试。在跑全量数据训练前，通过一个 Dummy 批量输入，强制断言输出结果的维度（Shape）是否符合预期，防止 Broadcast 机制引发难以察觉的静默 Bug。

## 4. 最终交付物 (Final Deliverables)
1. **完整源码集**: 包含数据处理、模型定义、训练逻辑的 `src/d2l_pt/` 包。
2. **知识沉淀库**: 结构化的 Markdown 笔记集合。
3. **环境一键包**: 通过 `scripts/verify_env.py` 和 `requirements.txt` 可在任意新机器上实现 10 分钟内环境 Ready。