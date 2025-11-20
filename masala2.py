soz = input("So'ni kiriting: ").lower()

f = open('asciharf.txt', 'r')

matn = f.read()

if soz in matn:
    print("Bu soz Bor")
else:
    print("Bu soz Yoq")
