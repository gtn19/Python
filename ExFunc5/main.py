def list_upper(list):
    for i in range(len(list)):
        list[i] = list[i].upper()
    return list

print(list_upper(['a', 'b', 'c', 'd', 'e']))