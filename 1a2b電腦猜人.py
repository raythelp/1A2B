"""
created by Ray Lin
2024/12/6
"""
from itertools import permutations
from collections import defaultdict

# 計算 1A2B 的結果
def calculate_ab(number, guess):
    A = sum(s == g for s, g in zip(number, guess))  # 數字和位置皆正確的數量
    B = sum(g in number for g in guess) - A        # 數字正確但位置不正確的數量
    return A, B

# 計算給定猜測數字的最大分區大小
def get_max_partition_size(guess, remaining_possibilities):
    partitions = defaultdict(int)
    for number_pick in remaining_possibilities:
        feedback = calculate_ab(number_pick, guess)
        partitions[feedback] += 1
    return max(partitions.values())

# 找出最佳猜測數字
def computer_best_guess(remaining_possibilities):
    min_max_remaining = float('inf')  # 初始化最小最大分區大小
    best_number_pick = remaining_possibilities[0]

    for guess in remaining_possibilities:
        max_partition_size = get_max_partition_size(guess, remaining_possibilities)
        if max_partition_size < min_max_remaining:
            min_max_remaining = max_partition_size
            best_number_pick = guess

    return best_number_pick

# 電腦進行猜測
def computer_guess():
    # 生成所有可能的四位數排列
    all_possibilities = [''.join(p) for p in permutations('0123456789', 4)]
    remaining_possibilities = all_possibilities.copy()
    attempts = 0

    print("遊戲開始！由玩家提供每次猜測的回饋（幾 A 幾 B）。")
    print("電腦將自動開始猜測。")

    # 第一次猜測固定為 0123
    guess = "0123"
    attempts += 1
    print(f"第 {attempts} 次猜測：{guess}")

    while True:
        try:
            feedback = input(f"請輸入對於 {guess} 結果的回饋 (格式為 A,B，例如 2,1)：")
            A, B = map(int, feedback.split(','))
            if A + B <= 4 and A >= 0 and B >= 0:
                break
            else:
                print("輸入無效！請確保 A 和 B 的總和不超過 4，且為非負整數。")
        except ValueError:
            print("輸入格式錯誤！請確保格式為 A,B，例如 2,1。")

    # 若第一次猜中，直接結束遊戲
    if A == 4:
        print(f"哈哈哈猜中了！答案是 {guess} 對吧！我只猜了 {attempts} 次喔！")
        return

    # 更新剩餘可能性列表
    remaining_possibilities = [
        p for p in remaining_possibilities if calculate_ab(p, guess) == (A, B)
    ]

    # 繼續猜測直到猜中
    while remaining_possibilities:
        guess = computer_best_guess(remaining_possibilities)
        attempts += 1
        print(f"第 {attempts} 次猜測：{guess}")

        while True:
            try:
                feedback = input(f"請輸入對於 {guess} 結果的回饋 (格式為 A,B，例如 2,1)：")
                A, B = map(int, feedback.split(','))
                if A + B <= 4 and A >= 0 and B >= 0:
                    break
                else:
                    print("輸入無效！請確保 A 和 B 的總和不超過 4，且為非負整數。")
            except ValueError:
                print("輸入格式錯誤！請確保格式為 A,B，例如 2,1。")

        # 若猜中，結束遊戲
        if A == 4:
            if attempts < 5:
                print(f"哈哈哈猜中了！答案是 {guess} 對吧！我只猜了 {attempts} 次喔！")
            else:
                print(f"哇勒！猜了 {attempts} 次才猜中 {guess}")
            return

        # 更新剩餘可能性列表
        remaining_possibilities = [
            p for p in remaining_possibilities if calculate_ab(p, guess) == (A, B)
        ]

    print("電腦無法找到符合的答案，可能有錯誤或輸入不一致。")

if __name__ == "__main__":
    print("請在每次猜測後輸入回饋幾 A 幾 B，格式為 A,B，例如 2,1。")
    computer_guess()

input("\n按 Enter 鍵以退出...")
