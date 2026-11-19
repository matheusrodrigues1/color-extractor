import unittest
import numpy as np
from PIL import Image
from color_extractor import extract_dominant_colors


class TestColorExtractor(unittest.TestCase):
    def test_extracts_requested_number_of_colors(self):
        pixels = np.zeros((20, 20, 3), dtype=np.uint8)
        pixels[:10, :, :] = [255, 0, 0]
        pixels[10:, :, :] = [0, 0, 255]
        result = extract_dominant_colors(Image.fromarray(pixels), 2)
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(sum(item["percentage"] for item in result), 100.0, places=1)

    def test_returns_hex_codes(self):
        image = Image.new("RGB", (10, 10), (10, 20, 30))
        result = extract_dominant_colors(image, 1)
        self.assertEqual(result[0]["hex"], "#0A141E")


if __name__ == "__main__":
    unittest.main()
