f = open("asciraqam.txt", "r")
numbers = f.read().split()

sentence = ""

for i in numbers:
    sentence += chr(int(i))


f2 = open("ascinatija.txt", "w")
f2.write(sentence)
print("Bajarildi")
