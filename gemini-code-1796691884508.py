import random

# 🛠️ Step 1：更新遊戲標題與規則
print("=" * 40)
print("🎲 歡迎來到【雙骰大對決】遊戲！ 🎲")
print("遊戲規則：")
print("1. 玩家與電腦每次各擲出兩顆骰子 (1~6點)。")
print("2. 豹子通殺：兩顆點數相同稱為「豹子」，無條件擊敗一般組合！")
print("3. 點數對決：若雙方皆為豹子或皆無豹子，則比較兩顆總和大小。")
print("4. 先獲得 3 勝的一方為最終贏家！")
print("=" * 40)

player_wins = 0
computer_wins = 0
round_num = 1

# 先獲得 3 勝者為最終贏家
while player_wins < 3 and computer_wins < 3:
    print(f"\n--- 第 {round_num} 回合 ---")
    input("👉 請按 Enter 鍵擲出你的骰子...")

    # 🛠️ Step 2：把「出拳」改成「隨機擲骰子」
    p_dice1 = random.randint(1, 6)
    p_dice2 = random.randint(1, 6)
    p_total = p_dice1 + p_dice2

    c_dice1 = random.randint(1, 6)
    c_dice2 = random.randint(1, 6)
    c_total = c_dice1 + c_dice2

    print(f"🧑 玩家擲出了：[{p_dice1}] 和 [{p_dice2}] (總點數：{p_total})")
    print(f"🤖 電腦擲出了：[{c_dice1}] 和 [{c_dice2}] (總點數：{c_total})")

    # 🛠️ Step 3：設計「豹子」偵測器
    p_leopard = (p_dice1 == p_dice2)
    c_leopard = (c_dice1 == c_dice2)

    if p_leopard:
        print("✨ 玩家擲出了【豹子】！")
    if c_leopard:
        print("⚠️ 電腦擲出了【豹子】！")

    # 🛠️ Step 4：全面改寫「勝負判斷」邏輯
    # 情況 A (玩家通殺)
    if p_leopard and not c_leopard:
        print("🎉 豹子通殺！玩家贏得這一局！")
        player_wins += 1
    # 情況 B (電腦通殺)
    elif c_leopard and not p_leopard:
        print("💥 電腦豹子通殺！電腦贏得這一局！")
        computer_wins += 1
    # 情況 C (一般比大小：雙方都有豹子，或都沒有豹子)
    else:
        if p_total > c_total:
            print("🎉 玩家點數較大，贏得這一局！")
            player_wins += 1
        elif c_total > p_total:
            print("💥 電腦點數較大，電腦贏得這一局！")
            computer_wins += 1
        else:
            print("🤝 雙方平手！本局無人得分。")

    print(f"📊 目前戰績 ➔ 玩家：{player_wins} 勝 | 電腦：{computer_wins} 勝")
    round_num += 1

# 最終結算
print("\n" + "=" * 40)
if player_wins == 3:
    print("🏆 恭喜你！率先取得 3 勝，成為雙骰之王！")
else:
    print("💻 很遺憾，電腦率先取得 3 勝，下次再挑戰吧！")
print("=" * 40)