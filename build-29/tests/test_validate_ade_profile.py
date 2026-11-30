import unittest

from validate_ade_profile import validate


class AdeProfileValidationTests(unittest.TestCase):
    def test_accepts_supervised_nonremovable_profile(self):
        self.assertEqual(validate({
            "profile": {"is_supervised": True, "is_mdm_removable": False}
        }), [])

    def test_rejects_removable_profile(self):
        self.assertIn("is_mdm_removable must be false", validate({
            "profile": {"is_supervised": True, "is_mdm_removable": True}
        }))

    def test_rejects_unsupervised_profile(self):
        self.assertIn("is_supervised must be true", validate({
            "profile": {"is_supervised": False, "is_mdm_removable": False}
        }))

    def test_rejects_missing_flags(self):
        self.assertEqual(len(validate({"profile": {}})), 2)


if __name__ == "__main__":
    unittest.main()
