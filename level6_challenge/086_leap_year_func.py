"""
第 086 题 · 闰年裁判员函数版
难度：★☆☆ ｜ 考查点：def · return

【题目】
把 014 题的闰年判断改写成函数 is_leap(year)：是闰年返回 True，否则返回 False。用它检验 1900、2000、2020、2021、2024 五个年份。

【怎么写】
把下面每个函数里的 pass 换成你的代码。main() 已经写好，直接运行本文件就能检验你的函数。
"""

def is_leap(year):
    """判断 year 是不是闰年：是返回 True，不是返回 False。"""
    # 在这里写你的代码
    pass


def main():
    # 期望输出：1900 False、2000 True、2020 True、2021 False、2024 True
    for y in [1900, 2000, 2020, 2021, 2024]:
        print(y, is_leap(y))


if __name__ == "__main__":
    main()
