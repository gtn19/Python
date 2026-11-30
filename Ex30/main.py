import random
n= 11
a = []
r = (n+1)/2
r2 = n/4
r3 = 3*n/4
n2=0
n3=0
median = 0
for i in range(n):
    a.append(random.randint(0, 100))

print(a)
a.sort()
print(a)
if n % 2 == 0:
    median = (a[int(r-1)] + a[int(r)])/2
else:
    median = a[int(r)]
n2=a[int(r2)]
n3=a[int(r3)]
print('median',median)
print('n2',n2)
print('n3',n3)