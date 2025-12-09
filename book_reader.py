import os


class BookReaderError(Exception):
    pass


class BookReader:
    def __init__(self, file_path, max_lines=20, max_chars=60):
        self.file_path = file_path
        self.max_lines = max_lines
        self.max_chars = max_chars

        self.pages = []
        self.current_page = 0

        self._load_and_prepare()

    def __len__(self):
        return len(self.pages)

    def _load_and_prepare(self):
        if not os.path.exists(self.file_path):
            raise BookReaderError("Fisierul nu exista: " + self.file_path)

        try:
            with open(self.file_path, "rt", encoding="utf-8") as f:
                text = f.read()
        except OSError as e:
            raise BookReaderError("Eroare la citirea fisierului: " + str(e))

        lines = self._split_into_lines(text, self.max_chars)
        pages = self._split_into_pages(lines, self.max_lines)

        if not pages:
            raise BookReaderError("Fisierul este gol sau nu are continut.")

        self.pages = pages
        self.current_page = 0

    def _split_into_lines(self, text, max_chars):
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

    def _split_into_pages(self, lines, max_lines):
        # imparte liniile in pagini
        pagini = []
        index = 0
        while index < len(lines):
            pagini.append(lines[index:index + max_lines])
            index += max_lines
        return pagini

    def _clear_screen(self):
        # curata ecranul
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")

    def _print_current_page(self):
        # afiseaza pagina curenta
        self._clear_screen()
        total = len(self.pages)
        pagina = self.pages[self.current_page]

        print("=" * 50)
        print(f"Fisier: {self.file_path}")
        print(f"Pagina {self.current_page + 1} / {total}")
        print("-" * 50)

        for linie in pagina:
            print(linie)

        print("=" * 50)
        print("Navigare: a - inapoi, d - inainte, q - iesire")

    def next_page(self):
        # trece la pagina urmatoare daca exista
        if self.current_page < len(self.pages) - 1:
            self.current_page += 1

    def previous_page(self):
        # trece la pagina anterioara daca exista
        if self.current_page > 0:
            self.current_page -= 1

    def run(self):
        while True:
            self._print_current_page()
            comanda = input("Comanda (a/d/q): ").strip().lower()

            if comanda == "q":
                break
            elif comanda == "a":
                self.previous_page()
            elif comanda == "d":
                self.next_page()
            # altfel ignoram si afisam din nou
