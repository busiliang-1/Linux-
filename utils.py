# -*- coding: utf-8 -*-
"""工具模块：时间格式化。兼容 Python 2.7 及 Python 3.x。"""
from datetime import datetime

TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def format_now():
    """返回当前系统时间的格式化字符串，如 2026-11-28 12:00:00。"""
    return datetime.now().strftime(TIME_FORMAT)