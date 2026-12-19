"""
环境体检 · 第一次使用本工程前运行一次

它做四件事：
  1. 检查 Python 版本（需要 3.8 及以上）
  2. 验证程序真的能运行
  3. 检查工程完整性（6 个关卡 100 题 + 100 份答案）
  4. 把全部 .py 文件做一次语法检查

怎么运行：
  终端：python3 check_env.py      （Windows：python check_env.py）
  或用 IDLE 打开本文件按 F5。
"""

import sys
from pathlib import Path

REQUIRED = (3, 8)
EXPECTED = {
    "level1_warmup": 10,
    "level2_branching": 15,
    "level3_loops": 20,
    "level4_strings_lists": 20,
    "level5_math_detective": 20,
    "level6_challenge": 15,
}

BASE = Path(__file__).resolve().parent


def check_version():
    v = sys.version_info
    label = f"{v.major}.{v.minor}.{v.micro}"
    if (v.major, v.minor) >= REQUIRED:
        print(f"[1/4] Python 版本 {label} √")
        return True
    print(f"[1/4] Python 版本 {label} ×（本工程需要 3.8 以上，请到 python.org 下载安装）")
    return False


def check_run():
    print("[2/4] 运行测试：print(6 * 7) 输出", 6 * 7, "√")
    return True


def check_files():
    print("[3/4] 工程完整性：", end="")
    ok = True
    total = 0
    for d, n in EXPECTED.items():
        folder = BASE / d
        got = len(list(folder.glob("[0-9][0-9][0-9]_*.py"))) if folder.is_dir() else 0
        total += got
        if got != n:
            print(f"\n      × {d} 应有 {n} 题，实际 {got}")
            ok = False
    answers = BASE / "answers"
    got_a = len(list(answers.glob("[0-9][0-9][0-9]_*_answer.py"))) if answers.is_dir() else 0
    if got_a != 100:
        print(f"\n      × answers 应有 100 份答案，实际 {got_a}")
        ok = False
    if ok:
        print(f"6 个关卡 {total} 题 + 100 份答案 √")
    return ok


def check_syntax():
    ok = True
    count = 0
    for f in sorted(BASE.rglob("*.py")):
        count += 1
        try:
            compile(f.read_text(encoding="utf-8"), str(f), "exec")
        except SyntaxError as e:
            print(f"      × 语法问题：{f.relative_to(BASE)} 第 {e.lineno} 行")
            ok = False
    if ok:
        print(f"[4/4] 语法检查：{count} 个 .py 文件全部通过 √")
    return ok


def main():
    print("==== 环境体检 ====")
    results = [check_version(), check_run(), check_files(), check_syntax()]
    print("==== 结果 ====")
    if all(results):
        print("全部通过，环境就绪！从 level1_warmup/001_intro_card.py 开始吧。")
    else:
        print("上面标 × 的项目需要先处理：")
        print("- 版本问题 → 到 python.org 安装新版 Python（Windows 记得勾选 Add python.exe to PATH）")
        print("- 文件问题 → 重新解压工程包，或对照 GitHub 仓库核对文件")
    print()


if __name__ == "__main__":
    main()
