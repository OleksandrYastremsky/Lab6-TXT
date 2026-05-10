from urllib.parse import unquote
import pyperclip


def decode_url(encoded_url):
    """Перетворює URL із %XX-послідовностей на читабельний рядок UTF-8.

    Стандартна функція unquote з модуля urllib.parse розпізнає
    послідовності виду %D0%A8 і декодує їх у відповідні символи UTF-8.
    """
    return unquote(encoded_url)


def main():
    encoded = (
        "https://uk.wikipedia.org/wiki/"
        "%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_"
        "%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"
    )

    encoded = (
        "https://uk.wikipedia.org/wiki/"
        "%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_"
        "%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"
    )

    print("Закодоване посилання:")
    print(encoded)

    decoded = decode_url(encoded)
    print("\nДекодоване посилання:")
    print(decoded)

    pyperclip.copy(decoded)
    print("\nПосилання скопійовано в буфер обміну.")
    print("Для перевірки можна вставити (Ctrl+V) у будь-яке поле.")

    from_clipboard = pyperclip.paste()
    print(f"\nПеревірка з буфера: {from_clipboard}")


if __name__ == "__main__":
    main()
