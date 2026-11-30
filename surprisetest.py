secret = 35
num = 0
lives = 5
while num != 35:
    for i in range(5):
        num = int(input("Enter a number between 1 and 50: "))
        if num < 35 and num >= 15:
            print("cold, it is higher")
            lives -= 1
            print("Remaining lives:", lives) 
        elif num < 15:
            print("Too cold, it is higher")
            lives -= 1
            print("Remaining lives:", lives) 
        elif num > 35 and num <=45:
            print("Hot, It is lower")
            lives -= 1
            print("Remaining lives:", lives)
        elif num > 45:
            print("too hot, it is lower")
            lives -= 1
            print("Remaining lives:", lives)
        else:
            break
    if lives == 0:
        print("You Lost! The correct number is", secret)
        break
if lives > 0:
    print("You won!")