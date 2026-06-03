import random
import time

class Character:
    def __init__(self, name, hp, atk):
        self.name = name
        self.hp = hp
        self.atk = atk

    def is_alive(self):
        return self.hp > 0

    def attack(self, opponent):
        # 基本の攻撃力に少しランダムな要素（振れ幅）を加える
        damage = self.atk + random.randint(-2, 3)
        if damage < 0:
            damage = 0
            
        opponent.hp -= damage
        print(f"⚔️ {self.name} の攻撃！ {opponent.name} に {damage} のダメージ！")
        if opponent.hp < 0:
            opponent.hp = 0
        print(f"   ({opponent.name} の残りHP: {opponent.hp})\n")
        time.sleep(1) # 画面が早く進みすぎないように1秒待つ

# --- ゲームのメイン処理 ---
def main():
    print("=== モンスターバトル、開幕！ ===")
    
    # プレイヤーとモンスターの作成 (名前, HP, 攻撃力)
    player = Character("あなた", hp=50, atk=10)
    monster = Character("スライム", hp=40, atk=8)

    print(f"{monster.name} が現れた！\n")

    # どちらかが倒れるまでループ
    while player.is_alive() and monster.is_alive():
        # 1. プレイヤーのターン
        player.attack(monster)
        if not monster.is_alive():
            print(f"🎉 勝った！ {monster.name} を倒した！")
            break

        # 2. モンスターのターン
        monster.attack(player)
        if not player.is_alive():
            print("💀 負けてしまった... Game Over")
            break

    print("=== ゲーム終了 ===")

if __name__ == "__main__":
    main()