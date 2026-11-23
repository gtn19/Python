import random
n= 11
a = []
r = (n+1)/2
for i in range(n):
    a.append(random.randint(0, 100))

print(a)
a.sort()
print(a)
r=a[int(r)]