#generator de labirinturi
import random
def genereaza(n,m):
    mat=[[1]*m for i in range(n)]
    mat[1][1]=0 #marginile sunt 1, punctul de plecare din stanga sus
    stiva=[(1,1)]
    while stiva:
        rand,col = stiva[-1]
        var=[] #variantele de a merge in continuare - sus, jos, st, dr
        for difrand , difcol in [(-2,0),(0,-2),(2,0),(0,2)]:
            randnou = rand+difrand
            colnou = col+difcol

            if 1<= randnou < n-1 and 1 <= colnou < m-1 and mat[randnou][colnou]==1:
                var.append((difrand, difcol))

           

        if var:
            difrand,difcol = random.choice(var)
            mat[rand + difrand//2][col + difcol//2] = 0
            mat[rand+difrand][col+difcol] = 0
            stiva.append((rand + difrand, col + difcol))
        else:
            stiva.pop() #un pas in spate, nu mai am unde sa merg

    start = (1, 1)
    stop = (n - 2, m - 2)
    return mat, start, stop

def salveaza(mat, start, stop, nume):
    with open(nume, "w", encoding="utf-8") as f:
        for rand in range(len(mat)):
            linie = ""
            for col in range(len(mat[0])):
                if (rand, col) == start:
                    linie += "S"
                elif (rand, col) == stop:
                    linie += "E"
                elif mat[rand][col] == 1:
                    linie += "1"
                else:
                    linie += "0"
            f.write(linie + "\n")

niveluri = {
    "usor": (9,15),
    "mediu":(21,31),
    "greu":(41,61),
}

def dimensiuni(nivel):
    minim, maxim = niveluri[nivel]
    n = random.randrange(minim, maxim+1, 2)
    m = random.randrange(minim, maxim+1, 2)
    return n , m

def citeste_nivel():
    while True:
        raspuns = input("Alege dificultatea (usor/mediu/greu): ").strip().lower()
        if raspuns in niveluri:
            return raspuns
        print("Incearca din nou.")

def afiseaza_linii(mat, start=None, stop=None, drum=None):
    n = len(mat)
    m = len(mat[0])
    if drum is None:
        drum = []

    def zid(rand,col):
        return 0<= rand < n and 0<= col < m and mat[rand][col] == 1

    caractere = {
        0: "·",
        1: "╵", 2: "╶", 4: "╷", 8: "╴",
        3: "└", 5: "│", 9: "┘", 6: "┌", 10: "─", 12: "┐",
        7: "├", 11: "┴", 13: "┤", 14: "┬",
        15: "┼",
    }

    for rand in range(n):
        linie = ""
        for col in range(m):
            if mat[rand][col] == 1:
                cod = 0
                if zid(rand - 1, col): cod += 1
                if zid(rand, col + 1): cod += 2
                if zid(rand + 1, col): cod += 4
                if zid(rand, col - 1): cod += 8
                linie += caractere[cod]
                linie += "─" if zid(rand, col + 1) else " "
            elif (rand, col) == start:
                linie += "S "
            elif (rand, col) == stop:
                linie += "E "
            elif (rand, col) in drum:
                linie += "• "
            else:
                linie += "  "
        print(linie)

if __name__ == "__main__":
    nivel = citeste_nivel()              
    n, m = dimensiuni(nivel)            
    print("Nivel:", nivel, "- dimensiune:", n, "x", m)

    mat, start, stop = genereaza(n, m)
    afiseaza_linii(mat, start, stop)
