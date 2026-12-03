def get_cats_info(path):
    """Читає файл з даними котів (id,name,age) і повертає список словників."""
    cats_info = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    cat_id, name, age = line.split(",")
                    cats_info.append({"id": cat_id, "name": name, "age": age})
                except ValueError:
                    print(f"Пропущено некоректний рядок: {line}")
    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return []
    except OSError as e:
        print(f"Помилка читання файлу: {e}")
        return []

    return cats_info


if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")
    print(cats_info)
