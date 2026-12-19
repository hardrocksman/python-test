"""
第 087 题 · 质数检查员函数版
难度：★★☆ ｜ 考查点：def · 提前 return

【题目】
把 034 题的质数判断写成函数 is_prime(n)，用 √n 优化，然后打印 2–50 的全部质数。

【怎么写】
把下面每个函数里的 pass 换成你的代码。main() 已经写好，直接运行本文件就能检验你的函数。
"""

def is_prime(n):
    """判断 n 是不是质数：是返回 True，不是返回 False。n 小于 2 时直接返回 False。"""
    # 在这里写你的代码
    pass


def main():
    # 期望输出：2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
    for n in range(2, 51):
        if is_prime(n):
            print(n, end=" ")
    print()


if __name__ == "__main__":
    main()
