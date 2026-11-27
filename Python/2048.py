pole = [[2, 0, 0, 2], [4, 16, 8, 2], [2, 64, 32, 4], [1024, 1024, 64, 0]]
for i in range(4):
    for j in range(4):
        print(pole[i][j], end=' ')
    print()




def move_left(pole):
    for i in range(4):
        for j in range(4):
            if pole[i][j] == 0:
                continue
            else:
                print(j)
                if j < 3:
                    if pole[i][j] == pole[i][j + 1]:
                        pole[i][j] *= 2
                        if j + 1 < 4:
                            pole[i][j + 1] = 0
            if pole[i][j] != 0 and pole[i][j - 1] == 0 and j > 0:
                pole[i][j-1] = pole[i][j]
                pole[i][j] = 0
    return pole

def move_right(pole):
    for i in range(4):
        for j in range(4):
            if pole[i][j] == 0:
                continue
            else:
                if j < 3:
                    if pole[i][j] == pole[i][j + 1]:
                        pole[i][j+1] *= 2
                        if j + 1 < 4:
                            pole[i][j] = 0
            if j + 1 < 4:
                if pole[i][j] != 0 and pole[i][j + 1] == 0:  
                    pole[i][j + 1] = pole[i][j]
                    print(pole[i][j])
                    pole[i][j] = 0
    return pole

move_right(pole)

for i in range(4):
    for j in range(4):
        print(pole[i][j], end=' ')
    print()