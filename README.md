# linux测试项目

一个简单的 Python 小程序：循环打印当前系统时间（每秒一次），按 `Ctrl+C` 退出。

- 兼容 **Python 2.7** 及 Python 3.x（Linux 主机上的 Python 2.7 可直接运行）
- 仅使用 Python 标准库，**无需安装任何第三方依赖**
- 跨平台：Linux / Windows / macOS

## 项目功能

运行后每秒打印一行当前系统时间，格式为 `YYYY-MM-DD HH:MM:SS`，例如：

```
开始循环打印系统时间（每秒一次），按 Ctrl+C 退出。
2026-11-28 12:00:00
2026-11-28 12:00:01
2026-11-28 12:00:02
```

## 文件结构

```
linux测试项目/
├── main.py           # 主程序入口，循环打印系统时间
├── utils.py          # 工具模块，时间格式化
├── README.md         # 项目说明
├── requirements.txt  # 依赖说明（无第三方依赖）
└── .gitignore        # 排除缓存、虚拟环境、临时文件
```

## 运行方式

在 Linux 主机上拉取代码并运行：

```bash
git clone https://github.com/busiliang-1/Linux-.git
cd Linux-
python main.py
```

按 `Ctrl+C` 正常退出程序。

`main.py` 已包含 shebang（`#!/usr/bin/env python`）并在 git 中记录了可执行权限，
因此克隆后也可以直接运行：

```bash
./main.py
```

## 依赖安装方法

本项目只使用 Python 标准库（`time`、`datetime`），不需要安装第三方包，
因此无需执行 `pip install -r requirements.txt`（该文件仅作说明）。