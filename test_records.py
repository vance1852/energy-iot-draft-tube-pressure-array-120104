import unittest
from read_input import read_input


class RecordsTest(unittest.TestCase):
    def test_scene_inputs(self):
        '键相断点与盒实切晚于意向，独立盒第一帧还在恢复期。'
        _, r = read_input()
        self.assertLess(r['events'][4]['tick'],r['events'][8]['tick'])
        self.assertEqual(r['events'][9]['span'][1]-r['events'][8]['tick'],r['tube']['settle'])
        self.assertNotEqual(r['events'][1]['key'],r['events'][9]['key'])
