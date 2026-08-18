son = 1

while son <= 50:
    print(son)
    son = son + 2


yigindi = 0
son = int(input("Son kiriting: "))

while son >= 0:
    yigindi = yigindi + son
    son = int(input("Son kiriting: "))

print(yigindi)


son = 10

while son >= 1:
    print(son)
    son = son - 1


soni = 0
son = int(input("Son kiriting: "))

while son != 0:
    soni = soni + 1
    son = int(input("Son kiriting: "))

print(soni)


N = int(input("N kiriting: "))

daraja = 1

while daraja <= 5:
    print(N ** daraja)
    daraja = daraja + 1


katta = 0
son = int(input("Son kiriting: "))

while son != 0:
    if son > katta:
        katta = son
    son = int(input("Son kiriting: "))

print(katta)


N = int(input("N kiriting: "))

son = 1

while son <= N:
    if N % son == 0:
        print(son)
    son = son + 1


son = int(input("Son kiriting: "))

soni = 0

while son != 0:
    son = son // 10
    soni = soni + 1

print(soni)


son = 3

while son <= 100:
    print(son)
    son = son + 3


yigindi = 0

son = int(input("Son kiriting: "))

while son != 0:
    yigindi = yigindi + son
    son = int(input("Son kiriting: "))

print(yigindi)