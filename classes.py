import random

with open("seed.txt", "r") as f:
    text=f.read()
random.seed(text)

class BaseSlime:
    health=10
    level=1
    damage=random.randint(1,3)

class Player:
    health=20
    level=1
    damage_punch=random.randint(1,2)
    punch_level=1
    damage_sword=random.randint(2,6)
    sword_level=1
    items=[""]  # noqa: RUF012
    enemies_killed=0
    xp_left_for_levelup=25*level
