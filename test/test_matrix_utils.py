"""Tests for the Matrix ID validation used before inviting event attendees.

See https://spec.matrix.org/v1.10/appendices/#user-identifiers
"""

import unittest

from event_helper.matrix_utils import validate_matrix_id


class TestValidateMatrixId(unittest.TestCase):
    def test_accepts_a_valid_id_unchanged(self):
        self.assertEqual(
            validate_matrix_id("@alice:example.org"), "@alice:example.org"
        )

    def test_accepts_every_character_the_spec_allows_in_the_local_part(self):
        matrix_id = "@a.b-c_d=e/f+g123:example.org"
        self.assertEqual(validate_matrix_id(matrix_id), matrix_id)

    def test_fixes_a_missing_at_sign_when_asked(self):
        self.assertEqual(
            validate_matrix_id("alice:example.org", fix_at_sign=True),
            "@alice:example.org",
        )

    def test_rejects_a_missing_at_sign_by_default(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("alice:example.org")

    def test_rejects_none(self):
        with self.assertRaises(ValueError):
            validate_matrix_id(None)

    def test_rejects_an_empty_string(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("")

    def test_rejects_spaces(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@alice smith:example.org")

    def test_rejects_more_than_one_at_sign(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@alice@bob:example.org")

    def test_rejects_a_missing_domain(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@alice")

    def test_rejects_a_missing_local_part(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@:example.org")

    def test_rejects_more_than_one_colon(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@alice:example.org:8448")

    def test_rejects_characters_outside_the_spec(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@Alice:example.org")
        with self.assertRaises(ValueError):
            validate_matrix_id("@alice!:example.org")

    def test_rejects_an_invalid_domain(self):
        with self.assertRaises(ValueError):
            validate_matrix_id("@alice:not a domain")

    def test_rejects_an_id_longer_than_255_characters(self):
        long_local_part = "a" * 250
        with self.assertRaises(ValueError):
            validate_matrix_id(f"@{long_local_part}:example.org")

    def test_accepts_an_id_of_exactly_255_characters(self):
        domain = "example.org"
        local_part = "a" * (255 - len("@") - len(domain) - len(":"))
        matrix_id = f"@{local_part}:{domain}"
        self.assertEqual(len(matrix_id), 255)
        self.assertEqual(validate_matrix_id(matrix_id), matrix_id)


if __name__ == "__main__":
    unittest.main()
