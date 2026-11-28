import random

import classes


def game(save:int):
    player=classes.Player
    seed=make_seed()
    random.seed(seed)
    #Initial save
    save_changer(save, player.level, player.xp_left_for_levelup, player.enemies_killed, player.health, player.items, seed)
    #History
    input("You wake up near a campfire...")
    input("The last thing you remember was flying in a plane...")
    input("You stand up. You only have your clothes.")
    input("You see a paper 10 meters in front of you.")
    while True:
        print("1. Walk towards the paper")
        print("2. Stats")
        print("3. Save and quit")
        user_input=input("What do you want to do? ")
        #We check the input to see if it's a number
        try:
            user_input=int(user_input)
        #If it isn't we show our disbelief in a print
        except ValueError:
            print("Bruh.")

        #Continues the history
        if user_input==1:
            input("You walk towards the paper.")
        #Checks the player stats
        elif user_input==2:
            stats(player)
            print(" ")
        #Saves and quits
        elif user_input==3:
            save_changer(save, player.level, player.xp_left_for_levelup, player.enemies_killed, player.health, player.items, seed)
            return 0
        else:
            print("The option you chose isn't valid.")

def check_saves(save:int):
    with open(f'save{save}.txt', 'r') as file:
        for line in file:
            #Shows all the content in the selected save file
            print(line)
    user_input=input("Do you want to delete the save file? (y/N) ")
    #If the user input "y" it deletes the save
    if user_input.upper()=="Y":
        with open(f"save{save}.txt", "w") as file:
            pass
    else:
        pass

def make_seed()->int:
    #Generates a random seed
    seed=random.randint(0,2147483647)
    with open('seed.txt', 'w') as file:
        #Saves the seed in seed.txt
        file.write(repr(seed))
    return seed

def save_changer(save:int, level:int, xp_left_for_levelup:int, enemies_killed:int, health:int, items:list[str], seed:int)->None:
   with open(f"save{save}.txt", "w", encoding="utf-8") as file:
       #Saves the health, level, xp left for level-up, enemies killed, items (player) and seed (world)
       file.write(f"health: {health}\n")
       file.write(f"level: {level}\n")
       file.write(f"xp left for level-up: {xp_left_for_levelup}\n")
       file.write(f"enemies killed: {enemies_killed}\n")
       file.write(f"items: {items}\n")
       file.write(f"seed: {seed}\n")

def stats(player):
    #Prints the health, level and items the player has
    print(f"Health: {player.health}")
    print(f"Level: {player.level}")
    print(f"Items: {player.items}")
