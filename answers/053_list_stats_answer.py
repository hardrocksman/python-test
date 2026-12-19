"""
参考答案 · 第 053 题 列表体检报告
难度：★★☆ ｜ 考查点：一趟循环 · 多任务

思路：思路：一次遍历同时干三件事，这是效率意识的第一课。答案是：最大 99、最小 3、总和 190、平均 31.67（约）。
"""
nums = [23, 8, 45, 12, 99, 3]
big = nums[0]
small = nums[0]
total = 0
for n in nums:
    if n > big:
        big = n
    if n < small:
        small = n
    total = total + n
print("最大", big, "最小", small, "总和", total, "平均", total / len(nums))
