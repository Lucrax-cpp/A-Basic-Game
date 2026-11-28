import sys

import functions

not_valid="The option you chose isn't valid."

if __name__ == "__main__":
    while True:
        #We check if the save file is specified with the program
        if len(sys.argv)==2:
            functions.game(int(sys.argv[1]))
            break
        print("1. Play")
        print("2. Saves")
        print("3. Exit")
        play_or_save=input("Choose an option (a number): ")
        #We check if the input is a number
        if play_or_save.isdigit():
            play_or_save=int(play_or_save)
            #We check if the number is 1, 2 or 3
            if 1<=play_or_save<=3:
                #If it's 1 we start the game
                if play_or_save==1:
                    while True:
                        user_input=input("On what save do you want to keep the progress? (slots 1-3) ")
                        #We check if the input is a number and if it is between 1 and 3
                        if user_input.isdigit():
                            if 1<=int(user_input)<=3:
                                #We start the game
                                functions.game(int(user_input))
                                break
                        else:
                            print(not_valid)
                    break
                #If it's 2 we check the save files
                elif play_or_save==2:
                    user_input=input("What save do you want to check into? (slots 1-3) ")
                    #We check if the input is a number and if it is between 1 and 3
                    if user_input.isdigit():
                        if 1<=int(user_input)<=3:
                            #We check the save files
                            functions.check_saves(int(user_input))
                    else:
                        print(not_valid)
                        break
                #If it's 3 we exit the program and delete the seed just in case
                elif play_or_save==3:
                    with open("seed.txt", "w") as f:
                        pass
                    sys.exit(1)
            else:
                print(not_valid)
        else:
            print(not_valid)

    #We delete the seed from seed.txt when the program finishes
    with open("seed.txt", "w") as f:
        pass
