"""
参考答案 · 第 051 题 敏感词遮罩
难度：★☆☆ ｜ 考查点：replace · len

思路：思路：replace 全部替换，"*" * len(bad) 生成等长的星号串。进阶：不查长度只查「上下文中是否出现」的系统会漏掉拆开写的敏感词——想想这是为什么。
"""
text = input("输入一段话：")
bad = input("屏蔽词：")
new = text.replace(bad, "*" * len(bad))
print(new)
