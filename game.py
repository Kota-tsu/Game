import random
import time

class Character:
    def __init__(self, name, hp, max_hp, atk):
        self.name = name
        self.hp = hp
        self.max_hp = max_hp  # 回復用に最大HPも記憶しておく
        self.atk = atk

    def is_alive(self):
        return self.hp > 0

    def attack(self, opponent):
        damage = self.atk + random.randint(-2, 3)
        if damage < 0:
            damage = 0
        opponent.hp -= damage
        print(f"⚔️ {self.name} の攻撃！ {opponent.name} に {damage} のダメージ！")
        if opponent.hp < 0:
            opponent.hp = 0
        print(f"   ({opponent.name} の残りHP: {opponent.hp}/{opponent.max_hp})\n")
        time.sleep(1)

    def heal(self):
        heal_amount = random.randint(15, 25)
        self.hp += heal_amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        print(f"🧪 {self.name} は回復薬を使った！ HPが {heal_amount} 回復した。")
        print(f"   ({self.name} の現在のHP: {self.hp}/{self.max_hp})\n")
        time.sleep(1)

def main():
    print("====================================")
    print("   🎮 コマンド式・バトルゲーム 🎮   ")
    print("====================================\n")
    
    player = Character("あなた", hp=50, max_hp=50, atk=12)
    monster = Character("ドラゴン", hp=60, max_hp=60, atk=10)
    
    # プレイヤーのポーション（回復薬）の所持数
    potions = 3

    print(f"🔥 強敵 {monster.name} が目の前に現れた！\n")

    while player.is_alive() and monster.is_alive():
        # --- 1. プレイヤーのターン ---
        print(f"--- 【あなたのターン】 (HP: {player.hp}/{player.max_hp}) ---")
        print(f"1: 攻撃する")
        print(f"2: 回復薬を使う (残り: {potions}個)")
        
        choice = input("行動を選択してください (1 または 2): ")
        print("") # 改行用

        if choice == "1":
            player.attack(monster)
        elif choice == "2":
            if potions > 0:
                player.heal()
                potions -= 1
            else:
                print("❌ 回復薬がもうありません！ 隙ができてしまった！\n")
                time.sleep(1)
        else:
            print("❓ 焦って操作を間違えた！ 攻撃のチャンスを逃した！\n")
            time.sleep(1)

        if not monster.is_alive():
            print(f"🎉 素晴らしい！ {monster.name} を討伐した！")
            break

        # --- 2. モンスターのターン ---
        print(f"--- 【{monster.name} のターン】 ---")
        monster.attack(player)
        
        if not player.is_alive():
            print("💀 目の前が真っ暗になった... Game Over")
            break

    print("\n=== ゲーム終了 ===")

if __name__ == "__main__":
    main()