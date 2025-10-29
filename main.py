def count_paragraphs(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            paragraphs = 0
            in_paragraph = False
            for line in file:
                stripped = line.strip()
                if stripped:  # Непустая строка
                    if not in_paragraph:
                        paragraphs += 1
                        in_paragraph = True
                else:  # Пустая строка — конец абзаца
                    in_paragraph = False
            # Если файл закончился непустой строкой
            if in_paragraph:
                paragraphs += 1
        print(f"Количество абзацев: {paragraphs}")
        return paragraphs

    except FileNotFoundError:
        print("Файл не найден. Укажите правильный путь.")
        return 0

    except Exception as e:
        print(f"Ошибка: {e}")
        return 0

if __name__ == "__main__":
    encoding = "utf-8"
    res_path = "Puankare39.pdf"
    count_paragraphs(res_path)
