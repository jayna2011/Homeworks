#tapsrma-1
san = 1

while san <= 10:
    print(san)
    san += 1

#tapsrma-2

san = 2

while san <= 20:
    print(san)
    san += 2
    
#tapsrma-3

san = 1

while san <= 5:
    print(san, "nıń kvadratı:", san * san)
    san += 1

#tapsrma_4
san = 10

while san >= 1:
    print(san)
    san -= 1

#tapsrma_5

while True:
    san = int(input("San kirgiziń: "))

    if san > 0:
          print("Oń san")
    elif san < 0:
          print("Teris san")
    else:
          print("Dástúr tamamlandı!")
          break   

#tapsrma-7
numbers = [5, -3, 8, -1, 10, 4]

for san in numbers:
    if san < 0:
       continue
    print(san)

#tapsrma-8
numbers = [10, 20, 30, 50, 40, 15]

jiyindi = 0

for san in numbers:
    jiyindi += san
    print(jiyindi)

    if jiyindi > 100:
        print("Jiyindi 100 den astı!")
        break
#tapsrma-10
sonlar = [10, -5, 20, 0, 30, -8, 40]

for san in sonlar:
    if san < 0:
        continue

    if san == 0:
        break

    print(san)
