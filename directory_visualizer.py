import sys
from pathlib import Path

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    # если колорама не стоит забиваем на цвет
    class _NoColor:
        def __getattr__(self, name):
            return ""
    Fore = _NoColor()
    Style = _NoColor()


def visualize_directory(path, prefix=""):
    try:
        entries = sorted(path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    except PermissionError:
        print(f"{prefix}{Fore.RED}нет доступа{Style.RESET_ALL}")
        return

    for entry in entries:
        if entry.is_dir():
            print(f"{prefix}{Fore.YELLOW}{entry.name}/{Style.RESET_ALL}")
            visualize_directory(entry, prefix + "    ")
        else:
            print(f"{prefix}{Fore.GREEN}{entry.name}{Style.RESET_ALL}")


def main():
    if len(sys.argv) != 2:
        print("юзай: python directory_visualizer.py путь")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(f"{Fore.RED}нет такого пути {dir_path}{Style.RESET_ALL}")
        sys.exit(1)

    if not dir_path.is_dir():
        print(f"{Fore.RED}это не папка {dir_path}{Style.RESET_ALL}")
        sys.exit(1)

    print(f"{Fore.YELLOW}{dir_path.name}/{Style.RESET_ALL}")
    visualize_directory(dir_path)


if __name__ == "__main__":
    main()
