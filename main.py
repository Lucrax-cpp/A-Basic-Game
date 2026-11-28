import sys

import functions

not_valid="The option you chose isn't valid."

if __name__ == "__main__":
    while True:
        if len(sys.argv)==2:
            functions.game(int(sys.argv[1]))
            break
        print("1. Play")
        print("2. Saves")
        print("3. Exit")
        play_or_save=input("Choose an option (a number): ")
        if play_or_save.isdigit():
            play_or_save=int(play_or_save)
            if 1<=play_or_save<=2:
                if play_or_save==1:
                    while True:
                        user_input=input("On what save do you want to keep the progress? (slots 1-3) ")
                        if user_input.isdigit():
                            functions.game(int(user_input))
                            break
                        else:
                            print(not_valid)
                    break
                elif play_or_save==2:
                    user_input=input("What save do you want to check into? (slots 1-3) ")
                    if user_input.isdigit():
                        functions.check_saves(int(user_input))
                    else:
                        print(not_valid)
                        break
                elif play_or_save==3:
                    sys.exit(1)
            else:
                print(not_valid)
        else:
            print(not_valid)

    with open("seed.txt", "w") as f:
        pass
