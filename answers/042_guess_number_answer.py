"""
参考答案 · 第 042 题 猜数字游戏
难度：★★☆ ｜ 考查点：while · random · break

思路：思路：「永远先循环，猜中才 break」的写法叫死循环 + 出口。想想：用二分策略（每次猜区间中点），最多几次必中？答案在第六关 097 题等着你。
"""
import random
answer = random.randint(1, 100)
count = 0
while True:
    guess = int(input("猜一个 1-100 的数："))
    count = count + 1
    if guess > answer:
        print("大了")
    elif guess < answer:
        print("小了")
    else:
        print("猜对了！一共猜了", count, "次")
        break
