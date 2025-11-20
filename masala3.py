f = open('asciharf.txt', 'r')
matn = f.read()

matn_new = matn.title()

f2 = open('ascinatija.txt', 'w')
f2.write(matn_new)
print("bajarildi ")
