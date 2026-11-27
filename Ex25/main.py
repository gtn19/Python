#de 1 a 3

store = ""
list = ["ab",1,1.5,"ab",True]

store = list[0]
list[0] = list[len(list)-1]
list[len(list)-1] = store
print(list)

print(list[len(list)//2 ])

print(list[len(list)//2 ], list[len(list)//2 +1])


# de 4 a 8

list2 = []
i=0
while i<=10:
    list2.append(i)
    i+=1
print(list2)

list3 = []
for i in range(26):
    list3.append(chr(i+ord('a')))
print(list3)

letters = "acdef"
list4 = []
i=0
while i<len(letters):
    list4.append(letters[i])
    i+=1

print(list4)

s_find = "ab"
i = 0
s_count = 0
while i < len(list):
    if list[i] == s_find:
        s_count += 1
    i+=1
print(s_count)