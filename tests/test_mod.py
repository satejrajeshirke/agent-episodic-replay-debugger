import unittest
from replay_dbg.mod import ReplayDebugger
class T(unittest.TestCase):
    def test_s(self):
        r = ReplayDebugger(["a","b"]); self.assertEqual(r.step(), "a"); self.assertEqual(r.step(), "b")
