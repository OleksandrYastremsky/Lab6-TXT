import json

people = {
    "Ястремський":  ["Олександр", "Олександрович", 2005],
    "Шевченко":     ["Тарас",     "Григорович",    1814],
    "Франко":       ["Іван",      "Якович",        1856],
    "Українка":     ["Леся",      "Петрівна",      1871],
    "Костенко":     ["Ліна",      "Василівна",     1930],
    "Стус":         ["Василь",    "Семенович",     1938],
    "Гончар":       ["Олесь",     "Терентійович",  1918],
    "Коцюбинський": ["Михайло",   "Михайлович",    1864],
    "Сковорода":    ["Григорій",  "Савич",         1722],
    "Хвильовий":    ["Микола",    "Григорович",    1893],
}


def write_json(data, filename):
    """Записує словник у JSON-файл з кодуванням UTF-8 та збереженням кирилиці.

    Параметр ensure_ascii=False — ключовий: без нього всі не-ASCII символи
    зберігалися б у вигляді \\uXXXX-послідовностей.
    indent=4 робить файл читабельним для людини.
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def read_json(filename):
    """Читає JSON-файл у кодуванні UTF-8 і повертає словник."""
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    filename = "people.json"

    write_json(people, filename)
    print(f"Словник записано у файл '{filename}'.\n")

    data = read_json(filename)

    print("Зміст файлу (українські символи відображаються коректно):")
    print("-" * 70)
    for surname, info in data.items():
        first_name, middle_name, year = info
        print(f"{surname} {first_name} {middle_name}, {year} р.н.")
    print("-" * 70)


if __name__ == "__main__":
    main()
