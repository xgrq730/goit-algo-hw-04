def get_cats_info(path):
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
                    print(f"битая строка {line}")
    except FileNotFoundError:
        print(f"файла нет {path}")
        return []
    except OSError as e:
        print(f"не читается {e}")
        return []

    return cats_info


if __name__ == "__main__":
    # просто проверка что работает
    print(get_cats_info("cats_file.txt"))
