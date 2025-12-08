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
