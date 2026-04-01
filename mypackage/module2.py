def task2(filename, text_list):
    # записываем исходный текст
    with open(filename, "w") as f:
        f.write(" ".join(text_list))

    # читаем и очищаем пробелы
    with open(filename, "r") as f:
        text = f.read()

    cleaned = " ".join(text.split())

    # записываем в новый файл
    new_filename = filename.replace(".txt", "_cleaned.txt")
    with open(new_filename, "w") as f:
        f.write(cleaned)

    return cleaned