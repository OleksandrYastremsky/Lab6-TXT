UKR_ALPHABET = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
LAT_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

ORDER_MAP = {}

for index, letter in enumerate(UKR_ALPHABET):
    ORDER_MAP[letter] = index

for index, letter in enumerate(LAT_ALPHABET):
    ORDER_MAP[letter] = 100 + index


def sort_key(word):
    key = []
    for ch in word.upper():
        key.append(ORDER_MAP.get(ch, 999))
    return key


def custom_sort(words):
    return sorted(words, key=sort_key)


def main():
    with open("text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    print("Текст з файлу:")
    print(text)

    import re
    words = re.findall(r"[A-Za-zА-Яа-яҐґЄєІіЇї_]+", text)

    print("Список слів з тексту:")
    print(words)
    sorted_words = custom_sort(words)
    print("\nВідсортований список:")
    print(sorted_words)

    # Додатковий тестовий приклад із умови завдання
    print("\n--- Перевірка на прикладі з методички ---")
    example = ['English', 'інформація', 'android', 'Windows',
               'Добрий_день', 'матриця', 'актова_зала',
               'біоресурси', 'єдиний', 'кава']
    print("Вхідний список:")
    print(example)
    print("Відсортований список:")
    print(custom_sort(example))


if __name__ == "__main__":
    main()
