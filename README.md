# d2l-zh-pytorch 学习项目

本仓库以《动手学深度学习（PyTorch 版）》为主线，把“通读理解”变成“可运行的代码 + 可复盘的笔记 + 可验收的练习”。

你会同时完成三件事：

1. 读懂每一章在解决什么问题（概念与直觉）
2. 用 PyTorch 把关键实验跑起来（能复现、能改动、能观察）
3. 把章与章之间的连接补齐（从张量/自动微分一路到 CNN/RNN/Transformer 与工程化训练）

## 目录导航

- [学习计划](docs/learning_plan.md)
- [本书目录摘要](docs/book_toc.md)
- [每次学习的 Session 模板](docs/session_template.md)

## 环境准备

建议用 venv 或 conda，优先保证 `python3` 可用。

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

快速验证：

```bash
python3 scripts/verify_env.py
```

## 运行方式

本项目把每一章的“核心代码”沉淀在 `src/d2l_pt`，把“可运行的演示/练习入口”放在 `scripts/`，把“过程笔记与复盘”放在 `docs/` 与 `logs/`。

- 代码：`src/d2l_pt`
- 脚本：`scripts`
- 笔记：`docs`
- 学习日志：`logs`

