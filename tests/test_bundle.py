import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bundle_validate", ROOT / "scripts/validate.py")
validate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate)


class BundleTests(unittest.TestCase):
    def test_bundle_contract(self):
        self.assertEqual(validate.validate(ROOT), [])

    def test_no_machine_specific_payload(self):
        for base in (ROOT / "skills", ROOT / "agents", ROOT / "templates"):
            for path in base.rglob("*"):
                if path.is_file() and path.suffix in {".md", ".toml", ".example"}:
                    self.assertNotRegex(path.read_text().lower(), r"/users/[^/\s]+/|/home/[^/\s]+/")


if __name__ == "__main__":
    unittest.main()
