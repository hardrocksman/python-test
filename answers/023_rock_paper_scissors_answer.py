"""
参考答案 · 第 023 题 石头剪刀布（对战电脑）
难度：★★☆ ｜ 考查点：random · 组合判断

思路：思路：你赢的情形只有三种组合，全部 or 起来；剩下的（且不是平局）必然是电脑赢。行尾的 \ 表示代码换行续写。
"""
import random
me = input("出拳（石头/剪刀/布）：")
pc = random.choice(["石头", "剪刀", "布"])
print("电脑出了", pc)
if me == pc:
    print("平局！")
elif (me == "石头" and pc == "剪刀") or \
     (me == "剪刀" and pc == "布") or \
     (me == "布" and pc == "石头"):
    print("你赢了！")
else:
    print("电脑赢了！")
