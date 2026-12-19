"""
参考答案 · 第 057 题 手写 index
难度：★★☆ ｜ 考查点：查找 · 首次出现

思路：思路：pos 用 -1 当「哨兵」表示没找到——真实的 index 方法找不到时也会抛 ValueError 报错，这里用 -1 更温和。找到就 break，保证只记第一次。
"""
nums = [4, 8, 15, 16, 23, 15]
target = int(input("要找的数："))
pos = -1
for i in range(len(nums)):
    if nums[i] == target:
        pos = i
        break
if pos == -1:
    print("没找到")
else:
    print("第一次出现在下标", pos)
