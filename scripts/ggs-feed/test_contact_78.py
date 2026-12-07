import json
import unittest
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "contact78.json").read_text())
HOME = json.loads((HERE / "home75.json").read_text())
OPEN = json.loads((HERE / "open74.json").read_text())


class Contact78Test(unittest.TestCase):
    def test_contacts_match_the_other_ggs_slides(self):
        self.assertEqual(DATA["whatsapp"], "0823-4277-7723")
        self.assertEqual(DATA["whatsapp"], HOME["phone"])
        self.assertEqual(DATA["instagram"], "@ggsbeauty.hair.co")

    def test_hours_match_we_are_open(self):
        self.assertEqual(DATA["hours"], f'{OPEN["open"]} – {OPEN["close"]}')

    def test_booking_goes_through_instagram_bio_link(self):
        self.assertEqual(DATA["booking"], HOME["booking"])

    def test_png_is_feed_size(self):
        png = HERE.parents[1] / "public/ggs-feed/ggs-feed-78-contact-center.png"
        self.assertEqual(Image.open(png).size, (2160, 2880))


if __name__ == "__main__":
    unittest.main()
