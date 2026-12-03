def total_salary(path):
    """Читає файл із заробітними платами (Ім'я,Сума) і повертає (total, average)."""
    total = 0
    count = 0
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    name, salary = line.split(",")
                    total += int(salary)
                    count += 1
                except ValueError:
                    print(f"Пропущено некоректний рядок: {line}")
    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return 0, 0
    except OSError as e:
        print(f"Помилка читання файлу: {e}")
        return 0, 0

    average = total / count if count else 0
    return total, average


if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
