import unittest
from unittest.mock import patch

import main
import main_indeed


class DummyDriver:
    def quit(self):
        return None


class MainFlowTests(unittest.TestCase):
    def test_naukri_main_happy_path(self):
        with patch.object(main.constants, "validate_naukri_env"), \
             patch.object(main.DriverFactory, "create", return_value=DummyDriver()), \
             patch.object(main.LoginService, "login", return_value=True), \
             patch.object(main.HeadlineUpdater, "update", return_value=True), \
             patch.object(main.ResumeUploader, "upload", return_value=True), \
             patch.object(main.ResumeUploader, "confirm", return_value=True):
            main.main()

    def test_naukri_main_stops_when_login_fails(self):
        with patch.object(main.constants, "validate_naukri_env"), \
             patch.object(main.DriverFactory, "create", return_value=DummyDriver()), \
             patch.object(main.LoginService, "login", return_value=False), \
             patch.object(main.ResumeUploader, "upload") as upload_mock:
            main.main()

        upload_mock.assert_not_called()

    def test_indeed_main_happy_path(self):
        with patch.object(main_indeed.constants, "validate_indeed_env"), \
             patch.object(main_indeed.DriverFactory, "create", return_value=DummyDriver()), \
             patch.object(main_indeed.IndeedLoginService, "login", return_value=True), \
             patch.object(main_indeed.IndeedResumeUploader, "upload", return_value=True):
            main_indeed.main()

    def test_indeed_main_stops_when_login_fails(self):
        with patch.object(main_indeed.constants, "validate_indeed_env"), \
             patch.object(main_indeed.DriverFactory, "create", return_value=DummyDriver()), \
             patch.object(main_indeed.IndeedLoginService, "login", return_value=False), \
             patch.object(main_indeed.IndeedResumeUploader, "upload") as upload_mock:
            main_indeed.main()

        upload_mock.assert_not_called()

    def test_naukri_run_acquires_lock_and_calls_main(self):
        with patch.object(main, "acquire_single_instance_lock") as lock_mock, \
             patch.object(main, "main") as main_mock:
            main.run()

        lock_mock.assert_called_once_with(main.lock_file)
        main_mock.assert_called_once()

    def test_indeed_run_acquires_lock_and_calls_main(self):
        with patch.object(main_indeed, "acquire_single_instance_lock") as lock_mock, \
             patch.object(main_indeed, "main") as main_mock:
            main_indeed.run()

        lock_mock.assert_called_once_with(main_indeed.lock_file)
        main_mock.assert_called_once()


if __name__ == "__main__":
    unittest.main()
