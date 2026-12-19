"""
参考答案 · 第 088 题 回文函数与批量体检
难度：★☆☆ ｜ 考查点：def · 复用

思路：思路：中文「上海自来水来自海上」9 个字反转后完全一样，str 逐字符处理对中文同样有效。函数把「本领」和「使用」分开了。
"""
def is_hui(s):
    return s == s[::-1]

words = ["level", "apple", "noon", "上海自来水来自海上"]
for w in words:
    if is_hui(w):
        print(w, "→ 是回文")
    else:
        print(w, "→ 不是回文")
