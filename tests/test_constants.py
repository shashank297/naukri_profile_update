import tempfile
import unittest
from pathlib import Path

import constants


class ConstantsValidationTests(unittest.TestCase):
    def _pdf_file(self) -> str:
        tmp = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
        tmp.close()
        return tmp.name

    def test_validate_naukri_env_success(self):
        resume = self._pdf_file()
        self.addCleanup(lambda: Path(resume).unlink(missing_ok=True))

        constants.NAUKRI_USERNAME = "user"
        constants.NAUKRI_PASSWORD = "pass"
        constants.NAUKRI_RESUME_PATH = resume

        constants.validate_naukri_env()

    def test_validate_naukri_env_missing_credentials(self):
        resume = self._pdf_file()
        self.addCleanup(lambda: Path(resume).unlink(missing_ok=True))

        constants.NAUKRI_USERNAME = None
        constants.NAUKRI_PASSWORD = "pass"
        constants.NAUKRI_RESUME_PATH = resume

        with self.assertRaises(RuntimeError):
            constants.validate_naukri_env()

    def test_validate_indeed_env_success(self):
        resume = self._pdf_file()
        self.addCleanup(lambda: Path(resume).unlink(missing_ok=True))

        constants.INDEED_USERNAME = "user"
        constants.INDEED_PASSWORD = "pass"
        constants.INDEED_RESUME_PATH = resume

        constants.validate_indeed_env()

    def test_validate_resume_extension_fails(self):
        tmp = tempfile.NamedTemporaryFile(suffix=".txt", delete=False)
        tmp.close()
        self.addCleanup(lambda: Path(tmp.name).unlink(missing_ok=True))

        constants.INDEED_USERNAME = "user"
        constants.INDEED_PASSWORD = "pass"
        constants.INDEED_RESUME_PATH = tmp.name

        with self.assertRaises(RuntimeError):
            constants.validate_indeed_env()


if __name__ == "__main__":
    unittest.main()
