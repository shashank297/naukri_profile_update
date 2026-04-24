import logging
import sys

import constants
from core.driver import DriverFactory
from core.headline import HeadlineUpdater
from core.login import LoginService
from core.resume import ResumeUploader
from utils.lock import LockAcquireError, acquire_single_instance_lock

lock_file = "naukri.lock"

logging.basicConfig(level=logging.INFO, format="%(asctime)s : %(message)s")


def main() -> None:
    constants.validate_naukri_env()

    logging.info("Starting Naukri automation")
    driver = DriverFactory.create()

    try:
        login = LoginService(driver, constants.NAUKRI_USERNAME, constants.NAUKRI_PASSWORD)
        if not login.login():
            logging.error("Login failed, aborting run")
            return

        HeadlineUpdater(driver).update()

        uploader = ResumeUploader(driver, constants.NAUKRI_RESUME_PATH)

        uploaded = uploader.upload()
        if not uploaded:
            logging.error("Resume upload failed")
            return

        confirmed = uploader.confirm()
        if not confirmed:
            logging.warning("Resume uploaded but confirmation step skipped")

    finally:
        driver.quit()


def run() -> None:
    try:
        _lock_handle = acquire_single_instance_lock(lock_file)
    except LockAcquireError:
        sys.exit(0)

    main()


if __name__ == "__main__":
    run()
