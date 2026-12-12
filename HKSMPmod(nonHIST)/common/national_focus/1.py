import os

# Переходим в папку, где лежит сам скрипт 1.py
os.chdir(os.path.dirname(os.path.abspath(__file__)))

try:
    with open("improved_generic_tree.txt", "r", encoding="utf-8-sig") as f:
        lines = f.readlines()

    indent = 0
    formatted = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            formatted.append("\n")
            continue

        if stripped.startswith("}"):
            indent = max(0, indent - 1)

        formatted.append("\t" * indent + stripped + "\n")

        code_part = stripped.split("#")[0]
        open_braces = code_part.count("{")
        close_braces = code_part.count("}")

        if stripped.startswith("}"):
            indent = max(0, indent + open_braces - (close_braces - 1))
        else:
            indent = max(0, indent + open_braces - close_braces)

    with open("improved_generic_tree_formatted.txt", "w", encoding="utf-8-sig") as f:
        f.writelines(formatted)

    print("Готово! Файл improved_generic_tree_formatted.txt создан.")

except Exception as e:
    print("Ошибка:", e)

input("Нажмите Enter для выхода...")
