"""
created by Ray Lin
2024/12/6
"""

import random

def generate_number():
    number = list(range(10))
    random.shuffle(number)
    return ''.join(map(str, number[:4]))

def calculate_score(number, guess):
    a_count = sum(n == g for n, g in zip(number, guess))
    b_count = sum(number.count(g) for g in guess) - a_count
    return a_count, b_count

def main():
    print("歡迎遊玩1A2B遊戲")
    number = generate_number()
    attempts = 0

    while True:
        guess = input("請輸入一個數字不重複的4位數字:")
        if len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
            print("請重新輸入一組不重複的四位數字")
            continue

        attempts += 1
        a_count, b_count = calculate_score(number, guess)
        print(f'您猜測的結果為{a_count}A{b_count}B')

        if a_count == 4:
            print(f'恭喜你在經過{attempts}次嘗試後猜到我們的答案:{number}')
            break

if __name__ == "__main__":
    main()
    input("\n按 Enter 鍵以退出...")


 