Task2 最简代码模板
```python
from openai import OpenAI

# 初始化客户端
client = OpenAI(api_key="YOUR_API_KEY")

# 查询内容
query = "a patient has a low blood pressure and a high heart rate. Just give names of three most probable diseases."

# 调用 GPT-4，低温度（可靠）
response_low = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role":"user","content":query}],
    temperature=0.1
)

# 调用 GPT-4，高温度（多样）
response_high = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role":"user","content":query}],
    temperature=1.4
)

# 输出结果
print(response_low.choices[0].message.content)
print(response_high.choices[0].message.content)
```

🔹 模板解读（必背要点）

OpenAI(api_key=...) → 初始化客户端

query → 待问问题

temperature=0.1 → 可靠答案（适合诊断）

temperature=1.4 → 多样答案（创意/探索）

输出 response.choices[0].message.content → 获取模型回答

💡 记忆口诀：

Init client → define query → call GPT4 (low temp) → call GPT4 (high temp) → print answers