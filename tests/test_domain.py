import unittest
from fixtures import surface, difference, changed_pixels


class ImageTests(unittest.TestCase):
    def test_change_count(self):
        self.assertEqual(len(changed_pixels(difference(surface(), surface(True)))), 24)

    def test_dimensions(self):
        with self.assertRaises(ValueError):
            difference([[1]], [[1, 2]])

