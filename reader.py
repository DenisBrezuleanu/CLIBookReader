import sys
import os

from formatter import incarca_text, imparte_in_linii, imparte_in_pagini

MAX_LINES_PER_PAGE = 20
MAX_CHARS_PER_LINE = 60


def curata_ecranul():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def afiseaza_pagina(pagina_linii, nr_pagina, total_pagini):
    curata_ecranul()
    print("=" * 50)
    print(f"Pagina {nr_pagina + 1} / {total_pagini}")
    print("-" * 50)

    for linie in pagina_linii:
        print(linie)

    print("=" * 50)
    print("Navigare: a - inapoi, d - inainte, q - iesire")


def main():
    if len(sys.argv) < 2:
        print("Utilizare: python reader.py <fisier_text> [linii_pe_pagina] [caractere_pe_linie]")
        return

    cale_fisier = sys.argv[1]

    max_linii = MAX_LINES_PER_PAGE
    max_chars = MAX_CHARS_PER_LINE

    if len(sys.argv) >= 3:
        try:
            max_linii = int(sys.argv[2])
        except ValueError:
            print("Atentie: linii_pe_pagina nu este numar. Folosesc valoarea default.")

    if len(sys.argv) >= 4:
        try:
            max_chars = int(sys.argv[3])
        except ValueError:
            print("Atentie: caractere_pe_linie nu este numar. Folosesc valoarea default.")

    try:
        text = incarca_text(cale_fisier)
    except FileNotFoundError:
        print("Eroare: fisierul nu exista.")
        return
    except OSError:
        print("Eroare la citirea fisierului.")
        return

    linii = imparte_in_linii(text, max_chars)
    pagini = imparte_in_pagini(linii, max_linii)

    if not pagini:
        print("Fisierul este gol.")
        return

    pagina_curenta = 0
    total_pagini = len(pagini)

    while True:
        afiseaza_pagina(pagini[pagina_curenta], pagina_curenta, total_pagini)

        comanda = input("Comanda (a/d/q): ").strip().lower()
        if comanda == "q":
            break
        elif comanda == "a":
            if pagina_curenta > 0:
                pagina_curenta -= 1
        elif comanda == "d":
            if pagina_curenta < total_pagini - 1:
                pagina_curenta += 1


if __name__ == "__main__":
    main()
