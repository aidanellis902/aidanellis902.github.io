with open("robo.txt", "r") as file:
    name = file.readline()
    while name !="":
        score = file.readline()
        print("Team Name:", name.strip())
        print("Robo Rank Score:", score.strip())
        print()

        name=file.readline()