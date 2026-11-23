import random
i=0
r=0
while r < 100:
    r = i*3
    i+=1
    print(r)

i=0
r=0
while r < 100:
    r = i*5
    i+=1
    print(r)


o = [3,5]
ran = random.randint(0,1)
i=0
r=0
while r < 100:
    r = i*o[ran]
    i+=1
    print(r)

o = [3,5]
ran = random.randint(0,1)
i=0
r=0
while r < 10000:
    r = i*o[ran]
    i+=1
    print(r)