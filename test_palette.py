import unittest

from palette import generate_palette, hex_to_rgb


class TestPalette(unittest.TestCase):
    def test_hex_to_rgb(self):
        self.assertEqual(hex_to_rgb("#3B82F6"), (59, 130, 246))
        self.assertEqual(hex_to_rgb("000000"), (0, 0, 0))

    def test_palette_keys_and_format(self):
        palette = generate_palette("#3B82F6")
        self.assertEqual(
            set(palette), {"base", "tint", "shade", "complementary", "analogous"}
        )
        for value in palette.values():
            self.assertRegex(value, r"^#[0-9A-F]{6}$")

    def test_base_round_trips(self):
        self.assertEqual(generate_palette("#FF0000")["base"], "#FF0000")

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            generate_palette("#12345")


if __name__ == "__main__":
    unittest.main()
