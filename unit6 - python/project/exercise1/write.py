teams = int(input("How many teams are there? "))

with open("robo.txt", "w") as file:
    for i in range(teams):
        name=input("Enter team name: ")
        score=input("Enter Robo Rank score: ")

        file.write(name + "\n")
        file.write(score + "\n")
print("Team data saved!")