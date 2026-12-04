months=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
days=[31,28,31,30,31,30,31,31,30,31,30,31]
with open("the.txt", "r") as file:
    numbers=file.readlines()
position=0
for i in range(12):
    total=0
    for j in range(days[i]):
        total+=int(numbers[position])
        position+=1
    average=total/days[i]
    print(months[i], 'average "the"s:', round(average), "per day")