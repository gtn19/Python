txt = input('text')
r = ''
for i in range(len(txt),0, -1):
    r +=txt[i-1]
print(r)