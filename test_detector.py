import unittest
from datetime import datetime, timedelta
from detector import detect
from log_parser import parse_line

class DetectionTests(unittest.TestCase):
    def events(self, count, gap=1, status="FAILED", ip="192.0.2.50"):
        start = datetime(2026, 12, 14, 10, 0)
        return [(start + timedelta(minutes=i * gap), status, ip, "admin")
                for i in range(count)]
    def test_threshold(self):
        self.assertEqual(len(detect(self.events(5))), 1)
    def test_below_threshold(self):
        self.assertEqual(detect(self.events(4)), [])
    def test_slow_failures(self):
        self.assertEqual(detect(self.events(5, gap=10)), [])
    def test_success(self):
        self.assertEqual(detect(self.events(5, status="SUCCESS")), [])
    def test_separate_ips(self):
        events = self.events(3) + self.events(3, ip="192.0.2.51")
        self.assertEqual(detect(events), [])
    def test_invalid_log(self):
        self.assertIsNone(parse_line("bad log"))
        self.assertIsNone(parse_line("2026-12-14 10:00:00 FAILED bad admin"))
if __name__ == "__main__":
    unittest.main()