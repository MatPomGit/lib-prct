import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_prct import Frame, measure_quality, pair_frames

def depth(t=0, clock="sim", values=(1.0, 0.0, float("nan"), 3.0), sensor="d"):
    return Frame(sensor, clock, t, "depth", 2, 2, "m", values)

class PerceptionTests(unittest.TestCase):
    def test_quality(self):
        q = measure_quality(depth())
        self.assertEqual((q.valid_fraction, q.minimum, q.maximum, q.mean), (0.5, 1, 3, 2))
    def test_empty_valid(self):
        self.assertIsNone(measure_quality(depth(values=(0, -1, float("nan"), float("inf")))).mean)
    def test_shape_and_units(self):
        with self.assertRaises(ValueError):
            Frame("x", "sim", 0, "rgb", 1, 1, "uint8", (1, 2))
        with self.assertRaises(ValueError):
            Frame("x", "sim", 0, "depth", 1, 1, "mm", (1,))
        with self.assertRaises(ValueError):
            Frame("x", "sim", True, "rgb", 1, 1, "uint8", (1, 2, 3))
    def test_one_to_one_and_tolerance(self):
        a, b = [depth(10), depth(11)], [depth(10, sensor="r")]
        self.assertEqual(pair_frames(a, b, 5), [(a[0], b[0])])
        self.assertEqual(pair_frames([depth(100)], b, 5), [])
    def test_cross_clock_rejected(self):
        with self.assertRaises(ValueError):
            pair_frames([depth()], [depth(clock="other")], 1)
    def test_rgb_and_lwir(self):
        self.assertEqual(measure_quality(Frame("rgb","sim",0,"rgb",1,1,"uint8",(0,128,255))).valid_fraction,1)
        self.assertEqual(measure_quality(Frame("thermal","sim",0,"lwir",2,1,"K",(0,300))).mean,300)

class CameraTests(unittest.TestCase):
    def test_round_trip(self):
        from lib_prct import CameraIntrinsics
        camera = CameraIntrinsics(400, 500, 320, 240)
        point = camera.deproject(420, 290, 2)
        self.assertEqual(point, (0.5, 0.2, 2))
        self.assertEqual(camera.project(*point), (420, 290))
    def test_invalid_depth_and_intrinsics(self):
        from lib_prct import CameraIntrinsics
        with self.assertRaises(ValueError):
            CameraIntrinsics(0, 400, 0, 0)
        camera = CameraIntrinsics(400, 400, 0, 0)
        for z in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                camera.deproject(1, 2, z)
