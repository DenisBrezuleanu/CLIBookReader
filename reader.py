import sys

MAX_LINES_PER_PAGE = 20
MAX_CHARS_PER_LINE = 60


def incarca_text(cale_fisier):
    with open(cale_fisier, "rt", encoding="utf-8") as f:
        return f.read()


def imparte_in_linii(text, max_chars):
    cuvinte = text.split()
    linii = []
    linie_curenta = ""

    for cuv in cuvinte:
        if linie_curenta == "":
            if len(cuv) <= max_chars:
                linie_curenta = cuv
            else:
                # cuvant mai lung decat linia, il taiem simplu
                linii.append(cuv[:max_chars])
        else:
            # daca incape cu spatiu
            if len(linie_curenta) + 1 + len(cuv) <= max_chars:
                linie_curenta = linie_curenta + " " + cuv
            else:
                linii.append(linie_curenta)
                if len(cuv) <= max_chars:
                    linie_curenta = cuv
                else:
                    linii.append(cuv[:max_chars])
                    linie_curenta = ""

    if linie_curenta:
        linii.append(linie_curenta)

    return linii


def imparte_in_pagini(linii, max_lines):
    pagini = []
    index = 0
    while index < len(linii):
        pagini.append(linii[index:index + max_lines])
        index += max_lines
    return pagini


def afiseaza_pagina(pagina_linii, nr_pagina, total_pagini):
    print("=" * 50)
    print(f"Pagina {nr_pagina + 1} / {total_pagini}")
    print("-" * 50)

    for linie in pagina_linii:
        print(linie)

    print("=" * 50)


def main():
    if len(sys.argv) < 2:
        print("Utilizare: python reader_v1.py <fisier_text> [linii_pe_pagina] [caractere_pe_linie]")
        return

    cale_fisier = sys.argv[1]

    # valori default
    max_linii = MAX_LINES_PER_PAGE
    max_chars = MAX_CHARS_PER_LINE

    if len(sys.argv) >= 3:
        try:
            max_linii = int(sys.argv[2])
        except ValueError:
            print("Atentie: linii_pe_pagina nu este numar.")

    # nr de carac pe line
    if len(sys.argv) >= 4:
        try:
            max_chars = int(sys.argv[3])
        except ValueError:
            print("Atentie: caractere_pe_linie nu este numar.")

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

    while pagina_curenta < total_pagini:
        afiseaza_pagina(pagini[pagina_curenta], pagina_curenta, total_pagini)

        if pagina_curenta == total_pagini - 1:
            print("Ultima pagina. Apasa Enter pentru iesire.")
            input()
            break

        comanda = input("Enter pentru pagina urmatoare, q pentru iesire: ").strip().lower()
        if comanda == "q":
            break

        pagina_curenta += 1


if __name__ == "__main__":
    main()
