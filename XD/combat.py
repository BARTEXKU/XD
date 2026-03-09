import random

def attack(attacker, defender, crit_chance = 0.2):
    damage = attacker["attack"]
    is_crit = random.random() < crit_chance
    if is_crit:
        damage = damage * 1.5
        print("Crit!!")
    defender["hp"] -= damage
    print(attacker["name"], "hits", defender["name"], "for", damage)