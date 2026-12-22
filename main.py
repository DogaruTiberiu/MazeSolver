import os
import shutil
import subprocess
import sys
import time

try:
    import curses
except ImportError:
    curses = None

from bfs import bfs
from generator import afiseaza_linii, citeste_nivel, dimensiuni, genereaza
from solutie import reconstruieste

FOLDER = os.path.dirname(os.path.abspath(__file__))

CARACTERE_ZID = {
    0: "·",
    1: "╵", 2: "╶", 4: "╷", 8: "╴",
    3: "└", 5: "│", 9: "┘", 6: "┌", 10: "─", 12: "┐",
    7: "├", 11: "┴", 13: "┤", 14: "┬",
    15: "┼", 16: "1", 17: "#", 18: "+", 19: "-", 20: "|",
}


def listeaza_fisiere(extensii):
    return [
        f for f in sorted(os.listdir(FOLDER))
        if f.lower().endswith(extensii)
    ]


def deschide_gui():
    print("Se deschide interfata grafica (inchide fereastra pentru a reveni la meniu)...")
    subprocess.run([sys.executable, "interfata.py"], cwd=FOLDER)


def genereaza_din_meniu():
    nivel = citeste_nivel()
    n, m = dimensiuni(nivel)
    print(f"Nivel: {nivel} - dimensiune: {n} x {m}")

    mat, start, stop = genereaza(n, m)
    afiseaza_linii(mat, start, stop)

    if input("Vrei sa il rezolvi acum? (d/n): ").strip().lower() == "d":
        ok = bfs(start, stop, n, m, mat)

        if ok == -1:
            print("Nu exista solutie!")
        else:
            drum = reconstruieste(stop, start, ok)
            print(f"Drum gasit: {ok[stop]} pasi")
            afiseaza_linii(mat, start, stop, set(drum))


def citeste_labirint(cale):
    with open(cale, "r", encoding="utf-8") as f:
        a = [linie.rstrip("\r\n") for linie in f if linie.rstrip("\r\n")]

    if not a:
        print("Fisierul maze.txt este gol.")
        return None

    latimi = {len(linie) for linie in a}
    if len(latimi) != 1:
        print("Fisierul maze.txt contine linii de lungimi diferite (pune un singur labirint in fisier).")
        return None

    n, m = len(a), len(a[0])
    term = shutil.get_terminal_size()
    max_linii, max_coloane = term.lines, term.columns

    if n > max_linii or m > max_coloane:
        print(
            f"Labirintul din maze.txt este prea mare pentru terminalul actual ({n}x{m}). "
            f"Maximul care incape acum este {max_linii} linii x {max_coloane} coloane. "
            "Mareste fereastra terminalului, micsoreaza fontul sau modifica maze.txt."
        )
        return None

    mat = [[0] * m for _ in range(n)]
    start = None
    stop = None

    for i in range(n):
        for j in range(m):
            ch = a[i][j]
            if ch in (" ", "S", "E", "0"):
                mat[i][j] = 0
            elif ch in CARACTERE_ZID.values():
                mat[i][j] = 1
            elif ch.isdigit():
                mat[i][j] = int(ch)
            else:
                mat[i][j] = 1

            if ch == "S":
                start = (i, j)
            if ch == "E":
                stop = (i, j)

    if start is None or stop is None:
        print("Fisierul maze.txt nu are marcate punctele S si E.")
        return None

    return a, mat, start, stop, n, m


def scrie_celula(stdscr, i, j, ch, max_y, max_x):
    if i == max_y - 1 and j == max_x - 1:
        try:
            stdscr.insstr(i, j, ch)
        except curses.error:
            pass
    else:
        stdscr.addstr(i, j, ch)


def animeaza_curses(a, drum, n, m):
    def ruleaza(stdscr):
        max_y, max_x = stdscr.getmaxyx()
        if n > max_y or m > max_x:
            return (False, max_y, max_x)

        try:
            curses.curs_set(0)
        except curses.error:
            pass

        try:
            for i in range(n):
                for j in range(m):
                    scrie_celula(stdscr, i, j, a[i][j], max_y, max_x)
                stdscr.refresh()

            for i, j in reversed(drum):
                scrie_celula(stdscr, i, j, "*", max_y, max_x)
                stdscr.refresh()
                time.sleep(0.25)

            stdscr.getch()
        finally:
            try:
                curses.curs_set(1)
            except curses.error:
                pass
        return (True, max_y, max_x)

    return curses.wrapper(ruleaza)


def rezolva_fisier():
    cale = os.path.join(FOLDER, "maze.txt")
    if not os.path.isfile(cale):
        print("Nu am gasit fisierul maze.txt in folderul proiectului.")
        return

    date = citeste_labirint(cale)
    if date is None:
        return
    a, mat, start, stop, n, m = date

    ok = bfs(start, stop, n, m, mat)

    if ok == -1:
        print("Nu exista solutie!")
        return

    drum = reconstruieste(stop, start, ok)
    afisat_in_curses = False

    if curses is not None:
        afisat_in_curses, max_y, max_x = animeaza_curses(a, drum, n, m)
        if not afisat_in_curses:
            print(
                f"Labirintul ({n}x{m}) nu incape in ecranul curses "
                f"({max_y} linii x {max_x} coloane). Afisare directa:"
            )

    if not afisat_in_curses:
        drum_set = set(drum)
        for i in range(n):
            print("".join("*" if (i, j) in drum_set else a[i][j] for j in range(m)))

    print(f"Drum gasit: {ok[stop]} pasi")
    print("(Pentru alt labirint, modifica fisierul maze.txt.)")


def rezolva_imagine():
    imagini = listeaza_fisiere((".png"))
    if not imagini:
        print("Nu exista imagini .png in folderul proiectului.")
        return

    print("\nImagini disponibile in proiect:")
    for idx, nume in enumerate(imagini, start=1):
        print(f"{idx}. {nume}")
    print("0. Inapoi")

    while True:
        alegere = input("Alege numarul imaginii: ").strip()
        if alegere == "0":
            return
        try:
            idx = int(alegere) - 1
        except ValueError:
            idx = -1
        if 0 <= idx < len(imagini):
            cale = os.path.join(FOLDER, imagini[idx])
            print(f"Ai ales: {imagini[idx]}")
            print("Click pe start, apoi pe final, apoi apasa ESC.")
            subprocess.run([sys.executable, "labirintimg.py", cale], cwd=FOLDER)
            return
        print("Optiune invalida. Incearca din nou.")


def meniu():
    while True:
        print("\n=== MAZE SOLVER ===")
        print("1. Deschide interfata grafica")
        print("2. Genereaza labirint")
        print("3. Rezolva labirint din fisier (maze.txt)")
        print("4. Rezolva labirint din imagine (.png)")
        print("0. Iesire")

        optiune = input("Alege optiunea: ").strip()

        if optiune == "1":
            deschide_gui()
        elif optiune == "2":
            genereaza_din_meniu()
        elif optiune == "3":
            rezolva_fisier()
        elif optiune == "4":
            rezolva_imagine()
        elif optiune == "0":
            print("La revedere!")
            break
        else:
            print("Optiune invalida. Incearca din nou.")


if __name__ == "__main__":
    meniu()
