🔹 python模板（背诵要点）

pipeline("translation", model=...) → 翻译文本

pipeline("summarization", model=...) → 文本摘要

pipeline("sentiment-analysis", model=...) → 情感分析

使用变量依次传递结果：french_text → translated → summary → sentiment_result