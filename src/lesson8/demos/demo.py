"""Запуск примеров со слайдов и контрпримеров из консоли."""

import argparse
from io import StringIO

import a_search
import b_project
import c_heap
import d_coins
import e_kruskal
import f_counting
import g_distance


# Буква, модуль, название, ввод и ожидаемый вывод из презентации.
TASKS = {
    "A": (a_search, "Последняя запись", "7 4\n-2 4 4 4 6 8 9", "4"),
    "B": (b_project, "Срок проекта", "5 4\n1 3\n2 3\n3 4\n2 5", "3"),
    "C": (c_heap, "Двоичная max-куча", "7\nADD 3\nADD 10\nADD 5\nMAX\nPOP\nPOP\nMAX", "10\n10\n5\n3"),
    "D": (d_coins, "Размен монет", "3 6\n1 3 4", "2"),
    "E": (e_kruskal, "Минимальное остовное дерево", "4 5\n2 4 5\n1 3 3\n1 2 1\n3 4 4\n2 3 2", "7"),
    "F": (f_counting, "Сортировка подсчётом", "6\n3 1 3 0 2 1", "0 1 1 2 3 3"),
    "G": (g_distance, "Расстояние Левенштейна", "кот\nскат", "2"),
}

EXTRA = {
    "A": ("Граница есть, а числа нет", "3 4\n1 3 5", "-1"),
    "B": ("BFS обнаруживает работу 4 раньше, чем она готова", "4 3\n1 4\n2 3\n3 4", "3"),
    "C": ("При POP нужно поднять правого ребёнка", "6\nADD 10\nADD 4\nADD 9\nADD 1\nPOP\nMAX", "10\n9"),
    "D": ("Монетами 2 и 4 нечётную сумму не набрать", "2 3\n2 4", "-1"),
    "E": ("Треугольник и изолированная вершина", "4 3\n1 2 1\n2 3 2\n1 3 3", "-1"),
    "F": ("Отрицательные значения и повторы", "3\n-2 0 -2", "-2 -2 0"),
    "G": ("Пустая исходная строка", "\nкот", "3"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", nargs="?", type=str.upper, choices=TASKS)
    parser.add_argument("--extra", action="store_true", help="разобрать дополнительные примеры")
    parser.add_argument("--stdin", action="store_true", help="прочитать свой пример с клавиатуры")
    args = parser.parse_args()
    if args.stdin and (not args.task or args.extra):
        parser.error("Для --stdin укажите одну задачу без --extra.")
    for key in [args.task] if args.task else TASKS:
        module, title, data, expected = TASKS[key]
        if args.extra:
            title, data, expected = EXTRA[key]
        print(f"\n{key}. {title}")
        if args.stdin:
            print("Введите данные по условию задачи.")
            read = input
        else:
            print("Ввод", data, sep="\n")
            read = StringIO(data + "\n").readline
        print("Ход решения")
        answer = str(module.solve(read, print))
        print("Ответ", answer, sep="\n")
        if not args.stdin and answer != expected:
            raise SystemExit(f"Ожидался ответ {expected!r}, получен {answer!r}")


if __name__ == "__main__":
    main()
