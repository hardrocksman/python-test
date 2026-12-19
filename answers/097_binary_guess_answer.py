"""
参考答案 · 第 097 题 二分反猜
难度：★★★ ｜ 考查点：二分思想 · 对数

思路：思路：每次猜中点，一次就把可能范围砍掉一半：100 → 50 → 25 → …，⌈log₂100⌉ = 7。二分查找是计算机科学最重要的思想之一，这道游戏就是它的原型。
"""
print("想一个 1~100 的数，我来猜！")
low = 1
high = 100
times = 0
while True:
    guess = (low + high) // 2
    times = times + 1
    reply = input(f"我猜是 {guess}，大了输入 1，小了输入 2，对了输入 3：")
    if reply == "1":
        high = guess - 1
    elif reply == "2":
        low = guess + 1
    elif reply == "3":
        print("我用", times, "次就猜中了！")
        break
    else:
        print("请输入 1、2 或 3")
