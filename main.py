import random
import sys
import time

hash_mapa_poteza = {}

def napraviTablu(tabla):
    horizontala = '  +---+---+---+---+---+---+---+---+'

    print('    1   2   3   4   5   6   7   8')
    print(horizontala)
    for y in range(8):
        print(y+1, end=' ')
        for x in range(8):
            print('| %s' % (tabla[x][y]), end=' ')
        print('|')
        print(horizontala)

def resetujTablu(tabla):
    for x in range(8):
        for y in range(8):
            tabla[x][y] = ' '

    tabla[3][3] = 'X'
    tabla[3][4] = 'O'
    tabla[4][3] = 'O'
    tabla[4][4] = 'X'

def novaTabla():
    tabla = []
    for i in range(8):
        tabla.append([' '] * 8)

    return tabla

def validanPotez(tabla, polje, xstart, ystart):
    if tabla[xstart][ystart] != ' ' or not naTabli(xstart, ystart):
        return False

    tabla[xstart][ystart] = polje

    if polje == 'X':
        drugoPolje = 'O'
    else:
        drugoPolje = 'X'

    obrnuti = []
    for xdirection, ydirection in [[0,1], [1,1], [1,0], [1,-1], [0,-1], [-1,-1], [-1,0], [-1,1]]:
        x, y = xstart, ystart
        x += xdirection
        y += ydirection
        if not naTabli(x, y):
            continue
        while tabla[x][y] == drugoPolje:
            x += xdirection
            y += ydirection
            if not naTabli(x, y):
                break
        if not naTabli(x, y):
            continue
        if tabla[x][y] == polje:
            while True:
                x -= xdirection
                y -= ydirection
                if x == xstart and y == ystart:
                    break
                obrnuti.append([x,y])

    tabla[xstart][ystart] = ' '
    if len(obrnuti) == 0:
        return False
    return obrnuti

def naTabli(x, y):
    return x >= 0 and x <= 7 and y >= 0 and y <=7

def tablaSaValidnimPotezima(tabla, polje):
    duplikat = kopijaTable(tabla)

    for x,y in validniPotezi(duplikat, polje):
        duplikat[x][y] = '.'
    return duplikat

def kopijaTable(tabla):
    duplikat = novaTabla()

    for x in range(8):
        for y in range(8):
            duplikat[x][y] = tabla[x][y]
    return duplikat

def validniPotezi(tabla, polje):
    validniPotezi = []

    for x in range(8):
        for y in range(8):
            if validanPotez(tabla, polje, x, y) != False:
                validniPotezi.append([x,y])

    return validniPotezi

def rezultatIgre(tabla):
    xscore = 0
    oscore = 0
    for x in range(8):
        for y in range(8):
            if tabla[x][y] == 'X':
                xscore += 1
            if tabla[x][y] == 'O':
                oscore += 1
    return {'X': xscore, 'O': oscore}

def izborPolja():
    polje = ''
    while not (polje == 'X' or polje == 'O'):
        print('Da li zelite da budete X ili O?')
        polje = input().upper()

    if polje == 'X':
        return ['X', 'O']
    else:
        return ['O', 'X']

def prviPotez():
    if random.randint(0, 1) == 0:
        return 'Kompjuter'
    else:
        return 'Igrac'

def igrajPonovo():
    print('Zelite li da igrate ponovo? (da ili ne)')
    return input().lower().startswith('d')

def napraviPotez(tabla, polje, xstart, ystart):
    obrnuti = validanPotez(tabla, polje, xstart, ystart)

    if obrnuti == False:
        return False

    tabla[xstart][ystart] = polje
    for x,y in obrnuti:
        tabla[x][y] = polje
    return True

def uCosku(x, y):
    return (x == 0 and y == 0) or (x == 7 and y == 0) or (x == 0 and y == 7) or (x == 7 and y == 7)

def potezIgraca(tabla, polje):
    cifre = '1 2 3 4 5 6 7 8'.split()
    while True:
        print('Unesite svoj potez, ili napisite kraj za kraj igre, ili hints da ukljucite/iskljucite hintove.')
        potez = input().lower()
        if potez == 'kraj':
            return 'kraj'
        if potez == 'hints':
            return 'hints'
        if len(potez) == 2 and potez[0] in cifre and potez[1] in cifre:
            x = int(potez[0]) - 1
            y = int(potez[1]) - 1
            if validanPotez(tabla, polje, x, y) == False:
                continue
            else:
                break
        else:
            print('Nije validan potez. Unesite x (cifra 1-8), zatim y (cifra 1-8).')
            print('Npr, 81 ce biti gornji desni cosak.')
    return [x, y]

def potezKompjutera(tabla, polje):
    if len(validniPotezi(tabla, polje)) <=5:
        vrednost, naj_potez = minimax(tabla, 6, 6, polje, polje, float('-inf'), float('inf'))
    else:
        vrednost, naj_potez = minimax(tabla, 4, 4, polje, polje, float('-inf'), float('inf'))
    
    return naj_potez

def prikaziPoene(poljeIgraca, poljeKompjutera):
    rezultati = rezultatIgre(glavnaTabla)
    print('Imate %s poena. Kompjuter ima %s poena.' % (rezultati[poljeIgraca], rezultati[poljeKompjutera]))

def minimax(tabla, dubina, maksimalna_dubina, polje, originalni_igrac, alfa, beta):
    if dubina == 0:
        return heuristika(tabla, originalni_igrac), None

    kljuc = str(tabla)

    # Da li je potez vec proveren
    if kljuc in hash_mapa_poteza:
        return hash_mapa_poteza[kljuc]

    if polje == originalni_igrac:
        najbolja_vrednost = float('-inf')
        najbolji_potez = None
        for potez in validniPotezi(tabla, polje):
            x, y = potez
            duplikat = kopijaTable(tabla)
            napraviPotez(duplikat, polje, x, y)
            vrednost, _ = minimax(duplikat, dubina - 1, maksimalna_dubina, suprotni_igrac(polje), originalni_igrac, alfa, beta)
            if vrednost > najbolja_vrednost:
                najbolja_vrednost = vrednost
                najbolji_potez = potez
                hash_mapa_poteza[kljuc] = (najbolja_vrednost, najbolji_potez)

            alfa = max(alfa, najbolja_vrednost)
            if alfa >= beta:
                break  # Prekidamo pretragu ako je alfa >= beta

        return najbolja_vrednost, najbolji_potez
    else:
        najbolja_vrednost = float('inf')
        najbolji_potez = None
        for potez in validniPotezi(tabla, polje):
            x, y = potez
            duplikat = kopijaTable(tabla)
            napraviPotez(duplikat, polje, x, y)
            vrednost, _ = minimax(duplikat, dubina - 1, maksimalna_dubina, suprotni_igrac(polje), originalni_igrac, alfa, beta)
            if vrednost < najbolja_vrednost:
                najbolja_vrednost = vrednost
                najbolji_potez = potez
                hash_mapa_poteza[kljuc] = (najbolja_vrednost, najbolji_potez)

            beta = min(beta, najbolja_vrednost)
            if alfa >= beta:
                break  # Prekidamo pretragu ako je alfa >= beta

        return najbolja_vrednost, najbolji_potez

def heuristika(tabla, polje):
    igrac = polje
    protivnik = suprotni_igrac(polje)

    broj_polja_igraca = 0
    broj_polja_protivnika = 0
    rubne_igrac = 0
    rubne_protivnik = 0
    d = 0

    X1 = [-1, -1, 0, 1, 1, 1, 0, -1]
    Y1 = [0, 1, 1, 1, 0, -1, -1, -1]
    V = [
        [20, -3, 11, 8, 8, 11, -3, 20],
        [-3, -7, -4, 1, 1, -4, -7, -3],
        [11, -4, 2, 2, 2, 2, -4, 11],
        [8, 1, 2, -3, -3, 2, 1, 8],
        [8, 1, 2, -3, -3, 2, 1, 8],
        [11, -4, 2, 2, 2, 2, -4, 11],
        [-3, -7, -4, 1, 1, -4, -7, -3],
        [20, -3, 11, 8, 8, 11, -3, 20]
    ]

    for i in range(8):
        for j in range(8):
            if tabla[i][j] == igrac:
                d += V[i][j]
                broj_polja_igraca += 1
            elif tabla[i][j] == protivnik:
                d -= V[i][j]
                broj_polja_protivnika += 1
            if tabla[i][j] != '-':
                for k in range(8):
                    x = i + X1[k]
                    y = j + Y1[k]
                    if (
                            x >= 0 and x < 8 and y >= 0 and y < 8 and
                            tabla[x][y] == '-'
                    ):
                        if tabla[i][j] == igrac:
                            rubne_igrac += 1
                        else:
                            rubne_protivnik += 1
                        break

    if broj_polja_igraca > broj_polja_protivnika:
        p = (100.0 * broj_polja_igraca) / (broj_polja_igraca + broj_polja_protivnika)
    elif broj_polja_igraca < broj_polja_protivnika:
        p = -(100.0 * broj_polja_protivnika) / (broj_polja_igraca + broj_polja_protivnika)
    else:
        p = 0

    if rubne_igrac > rubne_protivnik:
        f = -(100.0 * rubne_igrac) / (rubne_igrac + rubne_protivnik)
    elif rubne_igrac < rubne_protivnik:
        f = (100.0 * rubne_protivnik) / (rubne_igrac + rubne_protivnik)
    else:
        f = 0

    # Zauzetost coskova
    broj_polja_igraca = broj_polja_protivnika = 0
    if tabla[0][0] == igrac:
        broj_polja_igraca += 1
    elif tabla[0][0] == protivnik:
        broj_polja_protivnika += 1
    if tabla[0][7] == igrac:
        broj_polja_igraca += 1
    elif tabla[0][7] == protivnik:
        broj_polja_protivnika += 1
    if tabla[7][0] == igrac:
        broj_polja_igraca += 1
    elif tabla[7][0] == protivnik:
        broj_polja_protivnika += 1
    if tabla[7][7] == igrac:
        broj_polja_igraca += 1
    elif tabla[7][7] == protivnik:
        broj_polja_protivnika += 1
    c = 25 * (broj_polja_igraca - broj_polja_protivnika)

    # Blizina coskova
    broj_polja_igraca = broj_polja_protivnika = 0
    if tabla[0][0] == '':
        if tabla[0][1] == igrac:
            broj_polja_igraca += 1
        elif tabla[0][1] == protivnik:
            broj_polja_protivnika += 1
        if tabla[1][1] == igrac:
            broj_polja_igraca += 1
        elif tabla[1][1] == protivnik:
            broj_polja_protivnika += 1
        if tabla[1][0] == igrac:
            broj_polja_igraca += 1
        elif tabla[1][0] == protivnik:
            broj_polja_protivnika += 1
    if tabla[0][7] == '':
        if tabla[0][6] == igrac:
            broj_polja_igraca += 1
        elif tabla[0][6] == protivnik:
            broj_polja_protivnika += 1
        if tabla[1][6] == igrac:
            broj_polja_igraca += 1
        elif tabla[1][6] == protivnik:
            broj_polja_protivnika += 1
        if tabla[1][7] == igrac:
            broj_polja_igraca += 1
        elif tabla[1][7] == protivnik:
            broj_polja_protivnika += 1
    if tabla[7][0] == '':
        if tabla[7][1] == igrac:
            broj_polja_igraca += 1
        elif tabla[7][1] == protivnik:
            broj_polja_protivnika += 1
        if tabla[6][1] == igrac:
            broj_polja_igraca += 1
        elif tabla[6][1] == protivnik:
            broj_polja_protivnika += 1
        if tabla[6][0] == igrac:
            broj_polja_igraca += 1
        elif tabla[6][0] == protivnik:
            broj_polja_protivnika += 1
    if tabla[7][7] == '':
        if tabla[6][7] == igrac:
            broj_polja_igraca += 1
        elif tabla[6][7] == protivnik:
            broj_polja_protivnika += 1
        if tabla[6][6] == igrac:
            broj_polja_igraca += 1
        elif tabla[6][6] == protivnik:
            broj_polja_protivnika += 1
        if tabla[7][6] == igrac:
            broj_polja_igraca += 1
        elif tabla[7][6] == protivnik:
            broj_polja_protivnika += 1
    l = -12.5 * (broj_polja_igraca - broj_polja_protivnika)

    # Mobility
    broj_polja_igraca = len(validniPotezi(tabla, igrac))
    broj_polja_protivnika = len(validniPotezi(tabla, protivnik))
    if broj_polja_igraca > broj_polja_protivnika:
        m = (100.0 * broj_polja_igraca) / (broj_polja_igraca + broj_polja_protivnika)
    elif broj_polja_igraca < broj_polja_protivnika:
        m = -(100.0 * broj_polja_protivnika) / (broj_polja_igraca + broj_polja_protivnika)
    else:
        m = 0

    vrednost = (10 * p) + (860 * c) + (382.026 * l) + (78.922 * m) + (74.396 * f) + (10 * d)
    return vrednost


def suprotni_igrac(igrac):
    if igrac == 'X':
        return 'O'
    else:
        return 'X'


if __name__ == '__main__':
    while True:
        glavnaTabla = novaTabla()
        resetujTablu(glavnaTabla)
        poljeIgraca, poljeKompjutera = izborPolja()
        showHints = False
        red = prviPotez()
        print(red + ' igra prvi.')

        while True:
            if red == 'Igrac':
                if showHints:
                    tablaValidnihPoteza = tablaSaValidnimPotezima(glavnaTabla, poljeIgraca)
                    napraviTablu(tablaValidnihPoteza)
                else:
                    napraviTablu(glavnaTabla)
                prikaziPoene(poljeIgraca, poljeKompjutera)
                potez = potezIgraca(glavnaTabla, poljeIgraca)
                if potez == 'kraj':
                    print('Hvala sto ste igrali!')
                    sys.exit()
                elif potez == 'hints':
                    showHints = not showHints
                    continue
                else:
                    napraviPotez(glavnaTabla, poljeIgraca, potez[0], potez[1])

                if validniPotezi(glavnaTabla, poljeKompjutera) == []:
                    break
                else:
                    red = 'Kompjuter'

            else:
                napraviTablu(glavnaTabla)
                prikaziPoene(poljeIgraca, poljeKompjutera)
                input('Pritisni Enter da vidis potez kompjutera.')
                start_time = time.time()
                x,y = potezKompjutera(glavnaTabla, poljeKompjutera)
                end_time = time.time()
                elapsed_time = end_time - start_time
                napraviPotez(glavnaTabla, poljeKompjutera, x, y)
                print(elapsed_time)

                if validniPotezi(glavnaTabla, poljeIgraca) == []:
                    break
                else:
                    red = 'Igrac'

        napraviTablu(glavnaTabla)
        rezultati = rezultatIgre(glavnaTabla)
        print('X ima %s poena. O ima %s poena.' % (rezultati['X'], rezultati['O']))
        if rezultati[poljeIgraca] > rezultati[poljeKompjutera]:
            print('Pobedili ste!')
        elif rezultati[poljeIgraca] < rezultati[poljeKompjutera]:
            print('Izgubili ste!')
        else:
            print('Nereseno!')

        if not igrajPonovo():
            break
