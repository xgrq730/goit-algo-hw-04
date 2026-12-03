def total_salary(path):
    # читаем файл построчно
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
                    print(f"битая строка {line}")
    except FileNotFoundError:
        print(f"файла нет {path}")
        return 0, 0
    except OSError as e:
        print(f"не читается {e}")
        return 0, 0

    average = total / count if count else 0
    return total, average


if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    print(f"всего зарплат: {total} средняя: {average}")
