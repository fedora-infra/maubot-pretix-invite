import unittest

from event_helper.matrix_utils import validate_matrix_id


class TestValidateMatrixId(unittest.TestCase):
    """Validation tests for Matrix user IDs (spec v1.10 appendices)."""

    def test_valid_matrix_id(self):
        self.assertEqual(
            validate_matrix_id("@alice:example.org"),
            "@alice:example.org",
        )

    def test_missing_at_sign_is_fixed_when_requested(self):
        self.assertEqual(
            validate_matrix_id("alice:example.org", fix_at_sign=True),
            "@alice:example.org",
        )

    def test_existing_at_sign_is_not_duplicated_when_fix_requested(self):
        self.assertEqual(
            validate_matrix_id("@alice:example.org", fix_at_sign=True),
            "@alice:example.org",
        )

    def test_invalid_inputs(self):
        cases = [
            (None, "nonexistent value"),
            ("", "empty string"),
            ("@alice", "one : symbol"),
            ("alice", "one : symbol"),
            ("alice@example.org", "one : symbol"),
            ("@a b:example.org", "spaces"),
            ("@alice:example.org:8448", "more than one : symbol"),
            ("@foo@bar:example.org", "more than one @ symbol"),
            ("@ALICE:example.org", "illegal characters"),
            ("@alice:not a domain", "spaces"),
            ("@alice:invalid_domain", "domain portion"),
            ("@" + "a" * 250 + ":example.org", "255 characters"),
        ]
        for value, fragment in cases:
            with self.subTest(value=value):
                with self.assertRaises(ValueError) as ctx:
                    validate_matrix_id(value)
                self.assertIn(fragment, str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
