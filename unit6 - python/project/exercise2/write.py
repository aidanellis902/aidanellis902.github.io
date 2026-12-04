import random
with open("the.txt", "w") as file:
    for i in range(365):
        number=random.randint(0,100)
        file.write(str(number) + "\n")
print("All numbers written. ")