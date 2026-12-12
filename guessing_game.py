import random

def play_game():
    lucky_num = random.randint(1, 1000)
    while True:
        user_num = int(input("Guess the lucky number: "))

        if user_num == lucky_num:
            print("You won!!!, game over")
            break
        elif user_num > lucky_num:
            print("Too high")
        else:
            print("Too low")

print("Thank you for playing")


play_game()