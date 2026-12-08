# Javion Connelly
# 12/8/26
# Creating an rpg style text game

import random

MAX_AGILITY = 20
MAX_DODGE_CHANCE = 0.5  # Agility 20 = 50% dodge chance

BOSSES = {
    "1": {"name": "Squirrel", "hp": 100, "attack": 10, "defense": 5, "Agility": 20},
    "2": {"name": "Dragon", "hp": 250, "attack": 30, "defense": 20, "Agility": 8},
    "3": {"name": "Lion", "hp": 150, "attack": 18, "defense": 10, "Agility": 12},
}

PLAYER_TEMPLATE = {"name": "Hero", "hp": 150, "attack": 25, "defense": 8, "Agility": 13}


def choose_boss(name):
    print(f"{name} choose your Challenge!:")
    for key, boss in BOSSES.items():
        print(f"{key}. {boss['name']} (HP: {boss['hp']}, ATK: {boss['attack']}, "
                f"DEF: {boss['defense']}, AGI: {boss['Agility']})")
    print("R. Random")

    while True:
        choice = input("Enter your choice: ").strip().lower()
        if choice in BOSSES:
            return dict(BOSSES[choice])
        if choice == "r":
            return dict(random.choice(list(BOSSES.values())))
        print("Invalid choice. Try again.")


def dodge_chance(agility):
    return min(agility, MAX_AGILITY) / MAX_AGILITY * MAX_DODGE_CHANCE


def attack(attacker, defender, bonus=0):
    if random.random() < dodge_chance(defender["Agility"]):
        print(f"{attacker['name']} attacks, but {defender['name']} dodges!")
        return

    damage = max(1, attacker["attack"] + bonus - defender["defense"])
    defender["hp"] = max(0, defender["hp"] - damage)
    print(f"{attacker['name']} hits {defender['name']} for {damage} damage! "
            f"({defender['name']} HP: {defender['hp']})")


def player_turn(player, boss):
    while True:
        action = input("\n[A]ttack [H]eal  ").strip().lower()
        if action == "a":
            attack(player, boss)
            return
        if action == "h":
            amount = random.randint(15, 30)
            player["hp"] = min(PLAYER_TEMPLATE["hp"], player["hp"] + amount)
            print(f"You heal {amount} HP. (HP: {player['hp']})")
            return
        if action == "d":
            amount = random.randint(15, 30)
            player["hp"] = min(PLAYER_TEMPLATE["hp"], player["hp"] + amount)
            print(f"You heal {amount} HP. (HP: {player['hp']})")
        print("Invalid action.")


def battle(player, boss):
    print(f"\n=== {player['name']} vs {boss['name']} ===")
    while player["hp"] > 0 and boss["hp"] > 0:
        print(f"\n{player['name']} HP: {player['hp']} | {boss['name']} HP: {boss['hp']}")
        player_turn(player, boss)
        if boss["hp"] <= 0:
            break
        attack(boss, player)

    if player["hp"] > 0:
        print(f"\nYou defeated the {boss['name']}!")
    else:
        print(f"\nYou were defeated by the {boss['name']}...")


def main():
    print("⚔️Hello Welcome to the Coliseum!⚔️")
    print()

    name = input("What is your name Challenger?: ")

    boss = choose_boss(name)
    player = dict(PLAYER_TEMPLATE)
    player["name"] = name

    print(f"\nYou selected: {boss['name']}")
    print(f"HP: {boss['hp']} | ATK: {boss['attack']} | DEF: {boss['defense']} | AGI: {boss['Agility']}")

    battle(player, boss)


if __name__ == "__main__":
    main()