import sys

from book_reader import BookReader, BookReaderError


def parse_int(value, default):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def main():
    if len(sys.argv) < 2:
        print("Utilizare: python main.py <fisier_text> [linii_pe_pagina] [caractere_pe_linie]")
        return

    file_path = sys.argv[1]

    max_lines = 20
    max_chars = 60

    if len(sys.argv) >= 3:
        max_lines = parse_int(sys.argv[2], max_lines)
    if len(sys.argv) >= 4:
        max_chars = parse_int(sys.argv[3], max_chars)

    try:
        reader = BookReader(file_path, max_lines=max_lines, max_chars=max_chars)
    except BookReaderError as e:
        print("Eroare la initializare:", e)
        return

    try:
        reader.run()
    except KeyboardInterrupt:
        print("\nIesire din Book Reader.")


if __name__ == "__main__":
    main()
