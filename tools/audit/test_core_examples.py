"""Execute the published Phase 3.1 examples with section-local dependencies."""

import ast
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import unittest

CHECKS = runpy.run_path("scripts/check-python.py")
SNIPPETS = Path("content/classic-additions")
LANGUAGES = ("en", "zh")


def blocks(path):
    return CHECKS["extract_python_fences"](path)


def definitions(path, names):
    namespace = {}
    remaining = set(names)
    for block in blocks(Path(path)):
        for entry in CHECKS["parse_doctest_block"](block.body):
            tree = ast.parse(entry.source)
            if len(tree.body) == 1 and isinstance(tree.body[0], (ast.FunctionDef, ast.ClassDef)):
                name = tree.body[0].name
                if name in remaining:
                    exec(compile(tree, str(path), "exec"), namespace)
                    remaining.remove(name)
            if not remaining:
                return namespace
    raise AssertionError(f"Missing prerequisite definitions: {remaining}")


class CoreExamplesTest(unittest.TestCase):
    def repl(self, id, language, namespace=None):
        context = {} if namespace is None else namespace
        path = SNIPPETS / f"{id}.{language}.md"
        for block in blocks(path):
            for entry in CHECKS["parse_doctest_block"](block.body):
                with redirect_stdout(StringIO()) as output:
                    exec(compile(entry.source + "\n", str(path), "single"), context)
                self.assertEqual(output.getvalue().strip(), entry.expected.strip(), entry.source)
        return context

    def test_type_inspection_prints_rounded_float_and_preserves_boolean(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                self.repl("type-inspection", language)

    def test_conversion_examples_and_failure_boundary(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                self.repl("type-coercion", language)
                with self.assertRaises(ValueError):
                    int("34.56")
                self.assertEqual(int(-34.56), -34)
                self.assertEqual(2 + 0.5, 2.5)

    def test_annotation_does_not_reject_float_and_multiplication_rejects_string(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                context = self.repl("type-hints", language)
                with self.assertRaises(TypeError):
                    context["square"]("three")
                self.assertEqual(context["double"]("3"), "6.0")
                self.assertEqual(context["double"](3.5), 7.0)

    def test_position_init_and_fields_follow_dataclass_defaults(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                position = self.repl("data-classes", language)["Position"]
                point = position(1.0, 2.0)
                point.lat = 3.0
                self.assertEqual((point.lat, point.lon), (3.0, 2.0))
                self.assertEqual(position("north", 2.0).lat, "north")

    def test_timing_and_pair_count_use_only_the_classic_exp_prerequisites(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                context = definitions("docs/classic/2/8.md", ["exp", "square", "fast_exp"])
                path = SNIPPETS / f"growth-experiment.{language}.md"
                source = blocks(path)
                self.assertEqual(len(source), 3)
                for block in source:
                    tree = ast.parse(block.body)
                    last = tree.body.pop()
                    self.assertIsInstance(last, ast.Expr)
                    exec(compile(tree, str(path), "exec"), context)
                    value = eval(compile(ast.Expression(last.value), str(path), "eval"), context)
                    if block is source[-1]:
                        self.assertEqual(value, 3)
                    else:
                        self.assertGreaterEqual(value, 0.0)
                for n in (0, 10, 100, 400):
                    self.assertEqual(context["exp"](2, n), context["fast_exp"](2, n))
                comparisons = []

                class Item:
                    def __eq__(self, other):
                        comparisons.append(other)
                        return False

                self.assertEqual(context["overlap"]([Item()] * 3, [0] * 7), 0)
                self.assertEqual(len(comparisons), 21)

    def test_recursive_example_enumerates_only_as_requested(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                context = definitions("docs/classic/2/9.md", ["Link"])
                gen = self.repl("recursive-generators", language, context)["partitions_gen"]
                sequence = gen(6, 4)
                self.assertEqual(next(sequence).first, 4)
                self.assertEqual(list(next(sequence)), [4, 1, 1])
                self.assertEqual(list(gen(0, 0)), [()])
                self.assertEqual(list(gen(2, 0)), [])
                self.assertEqual(len(list(gen(6, 4))), 9)
