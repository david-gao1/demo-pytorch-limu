# 任务拆解与进度跟踪 (Tasks)

## 阶段 0: 工程基础设施初始化
- [x] 初始化目录结构
- [x] 编写环境验证脚本 `scripts/verify_env.py`
- [x] 提取书籍目录至 `docs/book_toc.md`
- [x] 制定并输出项目 Spec (`spec.md`, `tasks.md`, `checklist.md`)

## 阶段 1: 建立直觉与工程脚手架（书第 1-3 章）
- [ ] Session 1.1: 环境与张量基础 (Tensor & AutoGrad)
- [ ] Session 1.2: 线性回归与面向对象建模
- [ ] Session 1.3: Softmax 回归与基础分类

## 阶段 2: 核心架构：多层感知机与深度学习计算（书第 4-5 章）
- [ ] Session 2.1: 多层感知机与非线性激活
- [ ] Session 2.2: 模型选择、过拟合与权重衰减
- [ ] Session 2.3: 模型构造、自定义层与参数管理 (I/O)

## 阶段 3: 处理结构化数据：CNN 与计算机视觉（书第 6-7, 13 章）
- [ ] Session 3.1: 卷积层与汇聚层机制
- [ ] Session 3.2: 经典 CNN 架构 (LeNet & AlexNet)
- [ ] Session 3.3: 现代 CNN 架构 (ResNet 残差连接)

## 阶段 4: 处理序列数据：RNN 与 NLP 基础（书第 8-9, 14-15 章）
- [ ] Session 4.1: 序列模型与文本预处理
- [ ] Session 4.2: 循环神经网络 (RNN) 基础
- [ ] Session 4.3: 现代 RNN (GRU & LSTM) 与词嵌入

## 阶段 5: 前沿利器：注意力机制与大模型基础（书第 10 章）
- [ ] Session 5.1: 注意力机制基础
- [ ] Session 5.2: 自注意力与位置编码
- [ ] Session 5.3: Transformer 架构解析

## 阶段 6: 性能优化与工程落地（书第 11-12 章）
- [ ] Session 6.1: 现代优化算法 (Adam 等)
- [ ] Session 6.2: 多 GPU 分布式训练与异步计算

## 阶段 7: 计算机视觉高级应用（书第 13 章后半部分）
- [ ] Session 7.1: 目标检测基础与边界框 (Bounding Box)
- [ ] Session 7.2: 锚框与多尺度目标检测 (SSD/R-CNN 思想)
- [ ] Session 7.3: 语义分割与全卷积网络 (FCN)
- [ ] Session 7.4: 风格迁移 (Style Transfer)

## 阶段 8: 自然语言处理预训练与微调（书第 14-15 章）
- [ ] Session 8.1: 词嵌入进阶 (Word2Vec/GloVe 机制)
- [ ] Session 8.2: BERT 预训练模型深度解析
- [ ] Session 8.3: 针对下游任务微调 BERT (情感分析与自然语言推断)

## 阶段 9: 模型工程化部署与扩展 (工程外延)
- [ ] Session 9.1: 模型导出 (TorchScript / ONNX)
- [ ] Session 9.2: 使用 Java/C++ 后端加载与推理模型 (模型上线)