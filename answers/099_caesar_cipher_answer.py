"""
参考答案 · 第 099 题 凯撒密码
难度：★★★ ｜ 考查点：ord / chr · 加解密

思路：思路：先减 65 把 A–Z 变成 0–25，加 k 再 % 26 防止越过 Z，最后加 65 变回字母——「归一化、运算、还原」三步曲。2000 年前凯撒打仗就用它通信。
"""
def encrypt(text, k):
    result = ""
    for ch in text:
        if ch.isupper():
            result = result + chr((ord(ch) - 65 + k) % 26 + 65)
        elif ch.islower():
            result = result + chr((ord(ch) - 97 + k) % 26 + 97)
        else:
            result = result + ch
    return result

def decrypt(text, k):
    return encrypt(text, -k)

secret = encrypt("Hello Python", 3)
print(secret)              # Khoor Sbwkrq
print(decrypt(secret, 3))  # Hello Python
