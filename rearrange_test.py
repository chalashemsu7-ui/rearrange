import unittest

from rearrange import rearrange_name


class TestRearrange(unittest.TestCase):

    def test_basic_name(self):
        self.assertEqual(
            rearrange_name("Kale, Blue"),
            "Blue Kale"
        )

    def test_another_name(self):
        self.assertEqual(
            rearrange_name("Smith, John"),
            "John Smith"
        )

    def test_extra_spaces(self):
        self.assertEqual(
            rearrange_name("  Smith , John  "),
            "John Smith"
        )

    def test_name_without_comma(self):
        self.assertEqual(
            rearrange_name("John Smith"),
            "John Smith"
        )

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            rearrange_name(123)


if __name__ == "__main__":
    unittest.main()
