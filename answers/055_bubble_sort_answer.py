"""
参考答案 · 第 055 题 冒泡排序
难度：★★★ ｜ 考查点：嵌套循环 · 经典算法

思路：思路：外层管趟数（n−1 趟），内层管相邻比较；已经冒到末尾的部分不用再比，所以 range 里减 i。Python 的一行交换 a, b = b, a 在这里非常好用。
"""
nums = [5, 2, 9, 1, 7, 3]
for i in range(len(nums) - 1):
    for j in range(len(nums) - 1 - i):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]
print(nums)
