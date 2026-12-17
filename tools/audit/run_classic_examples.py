"""Run a reviewed, bounded set of Classic Edition code examples."""

import ast
import json
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile

CHECKS = runpy.run_path("scripts/check-python.py")


def definition(page, name, occurrence=0):
    return definition_in(Path(f"docs/classic/{page}.md"), name, occurrence)


def definition_in(path, name, occurrence=0):
    matches = []
    for block in CHECKS["extract_python_fences"](path):
        entries = CHECKS["parse_doctest_block"](block.body)
        for source in [r.source for r in entries] or [block.body]:
            try:
                tree = ast.parse(source)
            except SyntaxError:
                continue
            matches.extend(ast.get_source_segment(source, node) for node in tree.body
                           if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name == name)
    return matches[occurrence]


def sql(prefix):
    text = Path("docs/classic/4/3.md").read_text(encoding="utf-8")
    matches = re.findall(r"^sqlite> (.*?;)", text, re.M | re.S)
    return next(re.sub(r"\n\s*\.\.\.> ", "\n", item) for item in matches if item.startswith(prefix))


def run():
    cases = {
        "1.3.2-calls": (["from operator import add, mul", definition("1/3", "square"),
                         definition("1/3", "sum_squares")], "assert sum_squares(3, 4) == 25"),
        "1.7.5-partitions": ([definition("1/7", "count_partitions")],
                            "assert count_partitions(6,4) == 9\nassert count_partitions(0,4) == 1"),
        "2.2.2-rational": (["from math import gcd", definition("2/2", "rational", 1)],
                           "assert rational(8,12) == (2,3)"),
        "2.3.3-divisors": ([definition("2/3", "divisors")],
                           "assert divisors(1)==[1]\nassert sum(k for k in range(1,1) if 1%k==0)==0\n"
                           "assert [n for n in range(1,1000) if sum(divisors(n))==n]==[1,6,28,496]"),
        "2.3.3-perimeter": ([definition("2/3", name) for name in
                             ("divisors", "width", "perimeter", "minimum_perimeter")],
                            "assert minimum_perimeter(1) == 4\nassert minimum_perimeter(80) == 36"),
        "2.3.3-historical-filter": (["from operator import add"] + [definition("2/3", name) for name in
                                     ("keep_if", "reduce", "divisors_of", "sum_of_divisors", "perfect")],
                                    "assert divisors_of(1) == [1] and sum_of_divisors(1) == 1\n"
                                    "assert perfect(1) is True\n"
                                    "assert keep_if(perfect, range(1, 1000)) == [1, 6, 28, 496]"),
        "2.4.3-dict-order": ([], "numerals={'I':1,'V':5,'X':10}\nnumerals['I']=1\nnumerals['L']=50\n"
                                "assert list(numerals)==['I','V','X','L']"),
        "2.4.4-closure": ([definition("2/4", "make_withdraw")],
                           "a=make_withdraw(100)\nb=make_withdraw(100)\nassert (a(25),a(100),b(50),a(10)) == (75,'Insufficient funds',50,65)"),
        "2.8.3-square-root-boundary": (["from math import sqrt", definition("2/8", "count_factors")],
                                     "assert count_factors(576)==21\nassert count_factors(1)==1\n"
                                     "assert 5+4*sqrt(25)==5*sqrt(25)\nassert 5+4*sqrt(26)<5*sqrt(26)"),
        "3.3-exception": ([], "try:\n raise Exception('An error occurred')\nexcept Exception as error:\n"
                              " assert str(error)=='An error occurred'\nelse:\n raise AssertionError('expected exception')"),
        "4.2.2-iterator": ([], "d={'one':1,'two':2,'three':3}\nk=iter(d)\nassert next(k)=='one'\n"
                                 "assert next(k)=='two'\nd.pop('two')\ntry:\n next(k)\nexcept RuntimeError:\n pass\n"
                                 "else:\n raise AssertionError('expected RuntimeError')\nassert list(d)==['one','three']"),
        "4.2.5-generator": ([definition("4/2", "letters_generator")],
                            "g=letters_generator()\nassert next(g)=='a'\nassert list(g)==['b','c','d']"),
        "4.3.3-sql-join": (["import sqlite3", "db=sqlite3.connect(':memory:')",
                           "db.set_progress_handler(lambda: 1, 10000)",
                           f"db.execute({sql('create table cities as')!r})",
                           f"db.execute({sql('create table temps as')!r})"],
                          f"rows=list(db.execute({sql('select name, latitude, temp from')!r}))\n"
                          "assert sorted(rows)==[('Berkeley',38,68),('Minneapolis',45,55)]"),
        "4.8.5-lock-ownership": (["from threading import Lock, RLock, Thread"],
                                "basic = Lock()\nassert basic.acquire(False)\nassert not basic.acquire(False)\n"
                                "t = Thread(target=basic.release, daemon=True)\nt.start()\nt.join(2)\n"
                                "assert not t.is_alive() and basic.acquire(False)\nbasic.release()\n"
                                "owned = RLock()\nassert owned.acquire(False) and owned.acquire(False)\n"
                                "errors = []\ndef wrong_thread():\n try: owned.release()\n"
                                " except RuntimeError: errors.append(RuntimeError)\n"
                                "t = Thread(target=wrong_thread, daemon=True)\nt.start()\nt.join(2)\n"
                                "assert not t.is_alive() and errors == [RuntimeError]\nowned.release()\nowned.release()"),
    }
    for lang in ("en", "zh"):
        fragment = Path(f"content/classic-additions/perfect-number-erratum.{lang}.md")
        cases[f"2.3.3-proper-divisors-{lang}"] = (
            [definition_in(fragment, "proper_divisors")],
            "assert proper_divisors(1) == []\n"
            "assert [n for n in range(1, 1000) if sum(proper_divisors(n)) == n] == [6, 28, 496]",
        )
    # Each reviewed case uses small inputs, in-memory state and a hard process timeout.
    output = []
    # Some embedded distributions report their installation directory in sys.executable.
    launcher = sys.executable if Path(sys.executable).is_file() else shutil.which("python")
    if not launcher:
        raise RuntimeError("Cannot locate the Python launcher")
    scratch = Path(".temp").resolve()
    scratch.mkdir(exist_ok=True)
    for name, (context, checks) in cases.items():
        with tempfile.TemporaryDirectory(dir=scratch) as temporary:
            result = subprocess.run(
                [launcher, "-I", "-B", "-c", "\n".join([*context, checks])],
                cwd=temporary, capture_output=True, text=True, timeout=8,
            )
        output.append({"id": name, "status": "passed" if result.returncode == 0 else "failed",
                       "exit_code": result.returncode, **({"error": result.stderr} if result.returncode else {})})
    print(json.dumps({"python": sys.version.split()[0], "timeout_seconds": 8, "cases": output}, ensure_ascii=False))
    return any(item["status"] == "failed" for item in output)


if __name__ == "__main__":
    raise SystemExit(run())
