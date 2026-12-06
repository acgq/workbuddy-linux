from pathlib import Path
import tempfile
import unittest

from PIL import Image

from build import make_launcher_icon


class LauncherIconTests(unittest.TestCase):
    def test_icon_has_standard_size_and_preserves_color_and_alpha(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.png"
            target = Path(directory) / "workbuddy.png"
            Image.new("RGBA", (1024, 512), (24, 72, 120, 160)).save(source)

            make_launcher_icon(source, target)

            with Image.open(target) as icon:
                self.assertEqual(icon.format, "PNG")
                self.assertEqual(icon.size, (48, 48))
                self.assertEqual(icon.mode, "RGBA")
                self.assertEqual(icon.getpixel((24, 4)), (0, 0, 0, 0))
                self.assertEqual(icon.getpixel((24, 24))[3], 160)
                for actual, expected in zip(icon.getpixel((24, 24))[:3], (24, 72, 120)):
                    self.assertLessEqual(abs(actual - expected), 2)
