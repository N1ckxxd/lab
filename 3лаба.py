def read_file(file_path, mode='full'):

    try:
        if mode.lower() == 'full':
            with open(file_path, 'r') as file:
                content = file.read()
                print("Файл прочитан целиком:\n", content)
        elif mode.lower() == 'line-by-line':
            with open(file_path, 'r') as file:
                for line in file:
                    print("Строка:", line.strip())
        else:
            print("Неправильный режим. Доступные варианты: full или line-by-line.")
    except FileNotFoundError:
        print(f"Ошибка: Файл '{file_path}' не найден.")


def append_to_file(file_path, text):

    try:
        with open(file_path, 'a') as file:
            file.write(text + '\n')
            print(f"Текст успешно добавлен в файл {file_path}.")
    except Exception as e:
        print(f"Произошла ошибка при записи в файл: {e}")

def simple_write(filename,text):

    with open(filename, 'w', encoding='utf-8') as file:
        return file.write(text)

def simple_append(filename,text):
    with open(filename, 'a', encoding='utf-8') as file:
        return file.write(text + '\n')

text = input("Введите текст: ")
simple_write(".venv/user_input.txt", text)

if __name__ == "__main__":
    while True:
        filename = input("Введите название файла для чтения: ")
        method = input("Как хотите вывести файл? Выберите режим (full / line-by-line): ").strip().lower()

        if method in ['full', 'line-by-line']:
            break
        else:
            print("Вы ввели неправильный режим. Повторите попытку.")

    read_file(filename, method)

    new_text = input("Введите текст для записи в файл user_input.txt: ")
    append_to_file('.venv/user_input.txt', new_text)

print("Текст успешно записан в файл user_input.txt")