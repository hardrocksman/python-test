"""
参考答案 · 第 096 题 三局两胜
难度：★★★ ｜ 考查点：游戏循环 · 胜负计分

思路：思路：循环条件 win < 2 and lose < 2 就是游戏规则本身。程序写完先「当裁判」走一遍所有结局：2:0、2:1、1:2、0:2 各测一次。
"""
import random
win = 0
lose = 0
while win < 2 and lose < 2:
    me = input("出拳（石头/剪刀/布）：")
    pc = random.choice(["石头", "剪刀", "布"])
    print("电脑出了", pc)
    if me == pc:
        print("平局，重出！")
    elif (me == "石头" and pc == "剪刀") or \
         (me == "剪刀" and pc == "布") or \
         (me == "布" and pc == "石头"):
        win = win + 1
        print("这局你赢了！比分", win, ":", lose)
    else:
        lose = lose + 1
        print("这局电脑赢了！比分", win, ":", lose)
if win == 2:
    print("恭喜！你赢下了三局两胜！")
else:
    print("电脑获胜，再来一局？")
