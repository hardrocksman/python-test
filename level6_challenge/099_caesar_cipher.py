"""
第 099 题 · 凯撒密码
难度：★★★ ｜ 考查点：ord / chr · 加解密

【题目】
写两个函数实现凯撒密码：encrypt(text, k) 把每个字母在字母表里后移 k 位（Hello、k=3 → Khoor），decrypt(text, k) 负责解密。大小写保持不变，非字母原样保留。提示：ord 把字符变数字，chr 把数字变回字符。

【怎么写】
把下面每个函数里的 pass 换成你的代码。main() 已经写好，直接运行本文件就能检验你的函数。
"""

def encrypt(text, k):
    """把 text 里每个字母后移 k 位（凯撒加密），大小写保持、非字母原样。提示：ord 取编号，chr 变回字符，% 26 防止越过 Z。"""
    # 在这里写你的代码
    pass


def decrypt(text, k):
    """解密。想一想：后移 k 位再移回去，能不能复用 encrypt 一句话完成？"""
    # 在这里写你的代码
    pass


def main():
    # 期望输出：Khoor Sbwkrq ｜ Hello Python
    secret = encrypt("Hello Python", 3)
    print(secret)
    print(decrypt(secret, 3))


if __name__ == "__main__":
    main()
