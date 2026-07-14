import random


def show_status(player_hp, monster_hp, potion):
    print("\n" + "=" * 30)
    print(f"내 체력: {player_hp}")
    print(f"몬스터 체력: {monster_hp}")
    print(f"남은 포션: {potion}개")
    print("=" * 30)


player_hp = 100
monster_hp = random.randint(80, 120)
potion = 3
turn = 1

print("⚔️ 몬스터가 나타났다!")
print("몬스터를 쓰러뜨리면 승리합니다.")

while player_hp > 0 and monster_hp > 0:
    show_status(player_hp, monster_hp, potion)

    print(f"\n[ {turn}번째 턴 ]")
    print("1. 일반 공격")
    print("2. 강한 공격")
    print("3. 포션 사용")
    print("4. 도망가기")

    choice = input("행동을 선택하세요: ")

    if choice == "1":
        damage = random.randint(10, 20)
        monster_hp -= damage
        print(f"\n🗡️ 몬스터에게 {damage}의 피해를 입혔습니다.")

    elif choice == "2":
        # 강한 공격은 피해량이 크지만 실패할 수 있다.
        if random.random() < 0.65:
            damage = random.randint(20, 35)
            monster_hp -= damage
            print(f"\n💥 강한 공격 성공! {damage}의 피해를 입혔습니다.")
        else:
            print("\n💨 강한 공격이 빗나갔습니다.")

    elif choice == "3":
        if potion > 0:
            heal = random.randint(20, 35)
            player_hp = min(100, player_hp + heal)
            potion -= 1
            print(f"\n🧪 포션을 사용하여 체력을 {heal} 회복했습니다.")
        else:
            print("\n❌ 포션이 없습니다.")
            continue

    elif choice == "4":
        # 50% 확률로 도망에 성공한다.
        if random.random() < 0.5:
            print("\n🏃 도망에 성공했습니다.")
            break
        else:
            print("\n❌ 도망에 실패했습니다.")

    else:
        print("\n잘못된 입력입니다.")
        continue

    # 몬스터가 죽었으면 몬스터 공격을 실행하지 않는다.
    if monster_hp <= 0:
        break

    monster_damage = random.randint(8, 18)
    player_hp -= monster_damage
    print(f"👹 몬스터에게 {monster_damage}의 피해를 받았습니다.")

    turn += 1

if monster_hp <= 0:
    print("\n🎉 몬스터를 쓰러뜨렸습니다!")
    print(f"남은 체력: {max(player_hp, 0)}")

elif player_hp <= 0:
    print("\n💀 몬스터에게 패배했습니다.")

print("\n게임 종료")