fioles = [20,20,20,0]

# Vous allez verser le tiers du contenu de la première fiole dans la seconde, si c'est possible. S'il n'y a pas assez de place libre dans la seconde fiole pour accueillir le tiers du volume de la première, remplissez-la simplement à ras bord.
def check_max(i, d):
    if fioles[i] + (fioles[d] / 3) > 25 :
        fioles[d] -= 25 - fioles[i]
        fioles[i] += 25 - fioles[i] 
        print(fioles[i] + (fioles[d] / 3))
    else:
        fioles[i] = fioles[i] + (fioles[d] / 3)

for x in range(3):
    for i in range(3):
        check_max(i,x)

print(fioles)

#defaite