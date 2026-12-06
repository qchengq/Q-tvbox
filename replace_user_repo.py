#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把占位符 __USER__/__REPO__ 替换成真实 GitHub 用户名和仓库名"""
import sys, os, json
ROOT = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) != 3:
    print("用法: python3 replace_user_repo.py <GitHub用户名> <仓库名>")
    sys.exit(1)
user, repo = sys.argv[1], sys.argv[2]
placeholder = "https://raw.githubusercontent.com/__USER__/__REPO__/main/"
real = f"https://raw.githubusercontent.com/{user}/{repo}/main/"
count = 0
for dirpath, dirs, files in os.walk(ROOT):
    for fn in files:
        if not fn.endswith((".json", ".txt", ".md")):
            continue
        p = os.path.join(dirpath, fn)
        try:
            t = open(p, "r", encoding="utf-8").read()
        except Exception:
            continue
        if "__USER__" in t or "__REPO__" in t:
            open(p, "w", encoding="utf-8").write(t.replace("__USER__", user).replace("__REPO__", repo))
            count += 1
print(f"已替换 {count} 个文件中的占位符 -> {real}")
