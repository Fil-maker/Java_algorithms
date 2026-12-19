"""Формат пакета из сборщика экзаменационного контеста."""
from xml.sax.saxutils import quoteattr

SYMBOLS = {"≤": r"\le", "≥": r"\ge", "·": r"\cdot", "γ": r"\gamma", "α": r"\alpha", "Θ": r"\Theta",
           "≈": r"\approx", "×": r"\times", "←": r"\leftarrow", "→": r"\rightarrow", "′": "'"}


SUPERSCRIPTS = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def escape(s):
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch in "{}$&#%_":
            out.append("\\" + ch)
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == "−":
            out.append("$-$")
        elif ch in SUPERSCRIPTS:
            out.append(f"$^{{{SUPERSCRIPTS.index(ch)}}}$")
        elif ch in SYMBOLS and SYMBOLS[ch] != "'":
            out.append(f"${SYMBOLS[ch]}$")
        else:
            out.append(ch)
    return "".join(out)


def seconds(ms):
    s = ms // 1000
    return f"{s} секунд" + ("а" if s == 1 else "ы" if s in (2, 3, 4) else "")


def problem_tex(st, tl):
    ex = "\n".join(f"\\exmpfile{{example.{i:02d}}}{{example.{i:02d}.a}}%" for i in range(1, len(st["examples"]) + 1))
    notes = f"\\Note\n{st['notes']}\n\n" if st["notes"] else ""
    return (f"\\begin{{problem}}{{{escape(st['name'])}}}{{стандартный ввод}}{{стандартный вывод}}{{{seconds(tl)}}}{{256 мегабайт}}\n\n"
            f"{st['legend']}\n\n\\InputFile\n{st['input']}\n\n\\OutputFile\n{st['output']}\n\n"
            f"\\Examples\n\n{ex}\n\n{notes}\\end{{problem}}\n")


def num(x):
    return f"{x:.4f}".rstrip("0").rstrip(".") if x != int(x) else f"{x:.1f}"


def problem_xml(short, name, tl, n_tests, n_samples, checker, solutions, groups=None):
    """groups — список (имя, баллы, [номера тестов с 1]) для оценки по группам; примеры — группа 0."""
    if groups is None:
        tests = "\n".join('                <test method="manual" sample="true"/>' if i < n_samples else
                          '                <test method="manual"/>' for i in range(n_tests))
        groups_xml = ""
    else:
        meta = {i: ("0", 0.0) for i in range(1, n_samples + 1)}
        for gname, points, members in groups:
            for t in members:
                meta[t] = (gname, points / len(members))
        assert sorted(meta) == list(range(1, n_tests + 1)), "каждый тест должен входить ровно в одну группу"
        sample = ' sample="true"'
        tests = "\n".join(f'                <test method="manual"{sample if i <= n_samples else ""} group="{meta[i][0]}" points="{num(meta[i][1])}"/>'
                          for i in range(1, n_tests + 1))
        groups_xml = ("\n            <groups>\n"
                      '                <group feedback-policy="complete" name="0" points="0.0" points-policy="each-test"/>\n'
                      + "\n".join(f'                <group feedback-policy="points" name="{g}" points="{num(p)}" points-policy="complete-group"/>' for g, p, _ in groups)
                      + "\n            </groups>")
    checker_name = ' name="std::wcmp.cpp"' if checker == "wcmp" else ""
    sols = "\n".join(f'            <solution tag="{tag}">\n                <source path="solutions/{f}" type="{t}"/>\n            </solution>'
                     for f, t, tag in solutions)
    return f"""<?xml version="1.0" encoding="utf-8" standalone="no"?>
<problem revision="1" short-name="{short}" url="">
    <names>
        <name language="russian" value={quoteattr(name)}/>
    </names>
    <statements>
        <statement charset="UTF-8" language="russian" mathjax="true" path="statements/russian/problem.tex" type="application/x-tex"/>
    </statements>
    <judging input-file="" output-file="">
        <testset name="tests">
            <time-limit>{tl}</time-limit>
            <memory-limit>268435456</memory-limit>
            <test-count>{n_tests}</test-count>
            <input-path-pattern>tests/%02d</input-path-pattern>
            <answer-path-pattern>tests/%02d.a</answer-path-pattern>
            <tests>
{tests}
            </tests>{groups_xml}
        </testset>
    </judging>
    <files>
        <resources>
            <file path="files/testlib.h" type="h.g++"/>
        </resources>
    </files>
    <assets>
        <checker{checker_name} type="testlib">
            <source path="files/check.cpp" type="cpp.g++17"/>
            <copy path="check.cpp"/>
        </checker>
        <solutions>
{sols}
        </solutions>
    </assets>
</problem>
"""
