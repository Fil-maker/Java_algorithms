"""Собирает пакеты Polygon из условий и готовых тестов урока."""

import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

from package_format import escape, problem_tex, problem_xml

HERE = Path(__file__).resolve().parent
LESSON = HERE.parent
TASKS = {"A": "matrix-product", "B": "rectangle-sums",
         "C": "exact-length-walks", "D": "strassen-step"}
TIME_LIMIT = 5000


def statement(title, body):
    legend, rest = body.split("**Ввод.** ", 1)
    input_text, rest = rest.split("**Вывод.** ", 1)
    output, examples = rest.split("**Пример ввода**", 1)
    sample_blocks = re.findall(r"```text\n(.*?)```", examples, re.S)
    # Keep the equations in task D on separate lines.
    legend = re.sub(r"```text\n(.*?)```", lambda m: "\n\n".join(m[1].splitlines()), legend, flags=re.S)
    return {
        "name": title,
        "legend": escape(legend.strip()),
        "input": escape(input_text.strip()),
        "output": escape(output.strip()),
        "examples": list(zip(sample_blocks[::2], sample_blocks[1::2], strict=True)),
        "notes": "",
    }


def package(letter, short, st, destination):
    task = LESSON / "tasks" / letter
    inputs = task / "tests"
    samples = sorted(p.stem for p in inputs.glob("sample*.in"))
    middle = sorted(p.stem for p in inputs.glob("*.in") if p.stem not in {*samples, "max"})
    order = [*samples, *middle, "max"]
    cases = [( (inputs / f"{name}.in").read_bytes(),
               (inputs / f"{name}.out").read_bytes()) for name in order]
    expected_samples = [(inp.encode(), out.encode()) for inp, out in st["examples"]]
    if expected_samples != cases[:len(samples)]:
        raise ValueError(f"{letter}: примеры в условии и файлах тестов различаются")
    for name, (inp, expected) in zip(order, cases):
        run = subprocess.run([sys.executable, str(task / "solution.py")], input=inp,
                             stdout=subprocess.PIPE, check=True, timeout=TIME_LIMIT / 1000)
        if run.stdout.split() != expected.split():
            raise ValueError(f"{letter}/{name}: ответ решения отличается от эталона")
    groups = [("1", 6, list(range(len(samples) + 1, len(cases)))), ("2", 4, [len(cases)])]
    solutions = [("solution.py", "python.3", "main")]
    with ZipFile(destination, "w", ZIP_DEFLATED) as z:
        z.writestr("problem.xml", problem_xml(short, st["name"], TIME_LIMIT,
                   len(cases), len(samples), "wcmp", solutions, groups))
        z.writestr("statements/russian/problem.tex", problem_tex(st, TIME_LIMIT))
        for key in ("name", "legend", "input", "output", "notes"):
            z.writestr(f"statement-sections/russian/{key}.tex", st[key])
        for i, (inp, answer) in enumerate(expected_samples, 1):
            for folder in ("statements/russian", "statement-sections/russian"):
                z.writestr(f"{folder}/example.{i:02d}", inp)
                z.writestr(f"{folder}/example.{i:02d}.a", answer)
        for i, (inp, answer) in enumerate(cases, 1):
            z.writestr(f"tests/{i:02d}", inp)
            z.writestr(f"tests/{i:02d}.a", answer)
        z.write(HERE / "testlib.h", "files/testlib.h")
        z.write(HERE / "LICENSE-testlib", "files/LICENSE-testlib")
        for path in ("check.cpp", "files/check.cpp"):
            z.write(HERE / "wcmp.cpp", path)
        z.write(task / "solution.py", "solutions/solution.py")
    print(f"{destination.name}: {len(cases)} tests")


def main():
    md = (LESSON / "matrix-contest.md").read_text(encoding="utf-8")
    sections = re.findall(r"^## ([A-D])\. ([^\n]+)\n(.*?)(?=^## |\Z)", md, re.M | re.S)
    if [letter for letter, _, _ in sections] != list(TASKS):
        raise ValueError("Ожидались разделы A, B, C и D")
    output = LESSON / "contest"
    problems = output / "problems"
    problems.mkdir(parents=True, exist_ok=True)
    contest = ET.Element("contest")
    ET.SubElement(ET.SubElement(contest, "names"), "name", language="russian",
                  main="true", value="Урок 7. Матричный контест")
    entries = ET.SubElement(contest, "problems")
    archives = {}
    for letter, title, body in sections:
        short = TASKS[letter]
        archives[letter] = problems / f"{letter}-{short}.zip"
        package(letter, short, statement(title, body), archives[letter])
        ET.SubElement(entries, "problem", index=letter, path=f"problems/{letter}")
    with ZipFile(output / "contest.zip", "w", ZIP_DEFLATED) as full:
        full.writestr("contest.xml", ET.tostring(contest, encoding="utf-8", xml_declaration=True))
        for letter, path in archives.items():
            with ZipFile(path) as task:
                for name in task.namelist():
                    full.writestr(f"problems/{letter}/{name}", task.read(name))


if __name__ == "__main__":
    main()
