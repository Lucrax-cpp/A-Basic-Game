import random

import classes


def game(save:int):
    random.seed(make_seed())

def check_saves(save:int):
    with open(f'save{save}.txt', 'r') as file:
        for line in file:
            print(line)
    user_input=input("Do you want to delete the save file? (y/N) ")
    if user_input.upper()=="Y":
        with open(f"save{save}.txt", "w") as file:
            pass
    else:
        pass

def make_seed()->int:
    seed=random.randint(0,2147483647)
    with open('seed.txt', 'w') as file:
        file.write(repr(seed))
    return seed

def save_changer(save:int, level:int, xp_left_for_levelup:int, enemies_killed:int, health:int, items:list[str])->None:
   with open(f"save{save}.txt", "w", encoding="utf-8") as file:
       file.write(f"health: {health}\n")
       file.write(f"level: {level}\n")
       file.write(f"xp left for level-up: {xp_left_for_levelup}\n")
       file.write(f"enemies killed: {enemies_killed}\n")
       file.write(f"items: {items}\n")
