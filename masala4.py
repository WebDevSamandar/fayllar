with open("sonlar.txt", "r") as f:
    data = f.read().split()


numbers = [int(x) for x in data]


avg = sum(numbers) / len(numbers)


print(round(avg))