import unittest

from evals.check_schema_pilot import grade, recount


class JsonPilotTests(unittest.TestCase):
    def test_ignores_whitespace_and_object_order(self):
        self.assertEqual(grade({"Flags": [False, None], "id": "01"},
                               '{"id":"01", "Flags": [false, null]}'), "exact")

    def test_does_not_coerce_values_or_keys(self):
        for expected, answer in (([True], '[1]'), ([1], '[1.0]'),
                                 (['01'], '[1]'), ({'Id': None}, '{"id":null}'),
                                 ({'id': None}, '{}')):
            with self.subTest(answer=answer):
                self.assertEqual(grade(expected, answer), "wrong shape")

    def test_list_order_matters(self):
        self.assertEqual(grade(["01", "02"], '["02", "01"]'), "wrong value")

    def test_rejects_non_json_and_duplicate_keys(self):
        for answer in ('```json\n{}\n```', '{"id":2,"id":1}', '[NaN]', ''):
            with self.subTest(answer=answer):
                self.assertEqual(grade({}, answer), "invalid JSON")

    def test_recounts_plain_ab_without_diagnostic(self):
        case = {"id": "order", "expected": ["001"], "turns": {
            "A": {"completed": True, "output": '["001"]', "grade": "exact"},
            "B": {"completed": False, "output": "", "grade": "unscored"},
        }}
        self.assertEqual(recount({"cases": [case]}), {"A": {"exact": 1}, "B": {"unscored": 1}})

    def test_recount_requires_both_variants(self):
        with self.assertRaisesRegex(ValueError, "missing-case"):
            recount({"cases": [{"id": "missing-case", "turns": {}}]})


if __name__ == "__main__":
    unittest.main()
