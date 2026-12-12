"""Row shape rule: a cell the annotator did not read carries no box.

C2 requires the seven canonical keys of a transcribed row. A blank cell has no
mark on the page, so ``bbox`` and ``ink`` cannot be demanded of it without
inventing coordinates; the published schema already requires ``bbox`` only when
``state`` is ``PRESENT``. This test pins both directions.
"""

from __future__ import annotations

import unittest

from ec8abench.admissibility import _row_shape_problems


def label_with(rows):
    return {"rows": rows}


PRESENT = {
    "position": 1,
    "party": "A",
    "votes": 110,
    "state": "PRESENT",
    "bbox": [1181, 1389, 159, 99],
    "ink": "hand",
    "note": "figures 110",
}

BLANK = {
    "position": 2,
    "party": "AA",
    "votes": None,
    "state": "UNREAD",
    "note": "cell left blank; blank is not zero (rule 3.1)",
}


class RowShapeTest(unittest.TestCase):
    def test_blank_row_needs_no_bbox_or_ink(self):
        self.assertEqual(_row_shape_problems(label_with([BLANK])), [])

    def test_present_row_still_needs_bbox_and_ink(self):
        row = dict(PRESENT)
        del row["bbox"]
        del row["ink"]
        problems = _row_shape_problems(label_with([row]))
        joined = " ".join(problems)
        self.assertIn("missing bbox, ink", joined)

    def test_blank_row_still_needs_note(self):
        row = {k: v for k, v in BLANK.items() if k != "note"}
        problems = _row_shape_problems(label_with([row]))
        self.assertIn("missing note", " ".join(problems))

    def test_blank_row_may_omit_bbox_but_not_invent_one(self):
        row = dict(BLANK)
        row["bbox"] = [1, 2, 3, 4]
        self.assertEqual(_row_shape_problems(label_with([row])), [])

    def test_ink_hand_is_still_an_extra_key(self):
        row = dict(BLANK)
        row["ink_hand"] = "hand"
        self.assertIn("carries ink_hand", " ".join(_row_shape_problems(label_with([row]))))


if __name__ == "__main__":
    unittest.main()