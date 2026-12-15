import unittest
from pathlib import Path

from evals.check_audio_pilot import audit, times_fit

RECORD = Path(__file__).resolve().parents[1] / "evals" / "audio-pilot-whisper.json"


class AudioPilotTests(unittest.TestCase):
    def test_recounts_original_record_and_checks_audio_files(self):
        tally = audit(RECORD)
        self.assertEqual(tally["reference_words"], 44)
        self.assertEqual(tally["A"], {"edits": 17, "digit_edits": 10, "bad_times": 0})
        self.assertEqual(tally["B"], {"edits": 11, "digit_edits": 6, "bad_times": 2})

    def test_checks_even_word_times_inside_valid_segments(self):
        segment = {"start": 0, "end": 1.5, "words": [{"start": 1, "end": 2.1}]}
        self.assertFalse(times_fit([segment], 2))
        segment["words"][0]["end"] = 2
        self.assertTrue(times_fit([segment], 2))

    def test_rejects_reversed_or_nonfinite_times(self):
        for interval in ({"start": 1, "end": 0}, {"start": 0, "end": float("nan")},
                         {"start": -0.01, "end": 1}, {"start": 0, "end": 2.01}):
            with self.subTest(interval=interval):
                self.assertFalse(times_fit([interval], 2))
        self.assertFalse(times_fit([{"start": 0, "end": 1}], float("inf")))


if __name__ == "__main__":
    unittest.main()
