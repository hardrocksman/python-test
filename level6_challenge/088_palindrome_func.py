"""
第 088 题 · 回文函数与批量体检
难度：★☆☆ ｜ 考查点：def · 复用

【题目】
把 048 题的回文判断写成函数 is_hui(s)，用它体检一批词：level、apple、noon、上海自来水来自海上，逐个输出判断结果。

【怎么写】
把下面每个函数里的 pass 换成你的代码。main() 已经写好，直接运行本文件就能检验你的函数。
"""

def is_hui(s):
    """判断字符串 s 是不是回文：是返回 True，不是返回 False。"""
    # 在这里写你的代码
    pass


def main():
    # 期望输出：level → 是回文 ｜ apple → 不是回文 ｜ noon → 是回文 ｜ 上海自来水来自海上 → 是回文
    words = ["level", "apple", "noon", "上海自来水来自海上"]
    for w in words:
        if is_hui(w):
            print(w, "→ 是回文")
        else:
            print(w, "→ 不是回文")


if __name__ == "__main__":
    main()
