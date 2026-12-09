# m02u02L06 (Bir Sözcük Bul)

word = input("Bulmak istediğiniz sözcüğü girin: ").upper()
strn = input("Aramak istediğiniz stringi girin: ").upper()

bulundu = True
start = 0

for char in word:
    pos = strn.find(char, start)

    if pos == -1:
        bulundu = False
        break

    start = pos + 1

if bulundu:
    print("Evet")
else:
    print("Hayır")
