"""
参考答案 · 第 050 题 首字母大写器
难度：★★☆ ｜ 考查点：遍历 · 组装

思路：思路：w[0] 是首字母、w[1:] 是剩余部分。最后的 strip() 去掉句尾多拼的一个空格——组装字符串时「多出一个分隔符」是常见小坑。
"""
s = input("输入一句英文：")
words = s.split()
result = ""
for w in words:
    result = result + w[0].upper() + w[1:] + " "
print(result.strip())
