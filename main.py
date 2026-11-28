#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""主程序入口：循环打印当前系统时间，按 Ctrl+C 退出。

兼容 Python 2.7 及 Python 3.x，仅使用标准库，
可在 Linux / Windows / macOS 上直接运行：python main.py
"""
from __future__ import print_function

import time

from utils import format_now


def main():
    print("开始循环打印系统时间（每秒一次），按 Ctrl+C 退出。")
    try:
        while True:
            print(format_now())
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n程序已退出。")


if __name__ == "__main__":
    main()