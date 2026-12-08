# -*- coding: utf-8 -*-
"""第 1 周 · 练习 01：最小的 API 调用

目标（三件事，缺一不可）：
  1. 让它跑起来，看到模型回复；
  2. 看懂一次调用由哪几部分组成；
  3. 看懂 usage 里的三个数字。

运行前：pip install openai
运行：python 01_hello.py
"""

import os

from openai import OpenAI

# ---------- 1. 取 Key ----------
# 优先读环境变量；没有就让你手动粘贴。
# 这样 Key 永远不会出现在代码里，也就不会被提交到 GitHub。
API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not API_KEY:
    API_KEY = input("请粘贴你的 DeepSeek API Key（sk- 开头）：").strip()

# ---------- 2. 建客户端 ----------
# base_url 告诉 SDK：不要连 OpenAI，去连 DeepSeek。
client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")

# ---------- 3. 发一次请求 ----------
# messages 是一个列表，role 有三种：
#   system    给模型的规则，只在开头放一次
#   user      你说的话
#   assistant 模型之前说过的话（多轮对话要用）
resp = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一个简洁的助教，回答控制在 150 字以内。"},
        {"role": "user", "content": "用一句话解释什么是 token。"},
    ],
)

# ---------- 4. 看结果 ----------
print("=" * 50)
print("模型回复：")
print(resp.choices[0].message.content)
print("=" * 50)

print("本次用量：", resp.usage)
print(f"其中：输入 {resp.usage.prompt_tokens} / 输出 {resp.usage.completion_tokens}"
      f" / 合计 {resp.usage.total_tokens} tokens")
print("=" * 50)

# ---------- 5. 留给你改的三件事 ----------
# ① 把 user 那句话换成你自己想问的，再跑一次；
# ② 把 system prompt 改成"你是通信工程专业的助教"，看回答有什么变化；
# ③ 故意把 API Key 改错一个字母，跑一次，把报错信息完整读一遍。
