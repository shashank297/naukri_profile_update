import logging
import sys

import constants
from core.driver import DriverFactory
from indeed_core.login import IndeedLoginService
from indeed_core.resume import IndeedResumeUploader
from utils.lock import LockAcquireError, acquire_single_instance_lock

lock_file = "indeed.lock"

logging.basicConfig(level=logging.INFO, format="%(asctime)s : %(message)s")


def main() -> None:
    constants.validate_indeed_env()

    logging.info("Starting Indeed automation")
    driver = DriverFactory.create()

    try:
        login = IndeedLoginService(driver, constants.INDEED_USERNAME, constants.INDEED_PASSWORD)
        if not login.login():
            logging.error("Indeed login failed, aborting run")
            return

        uploader = IndeedResumeUploader(driver, constants.INDEED_RESUME_PATH)
        if not uploader.upload():
            logging.error("Indeed resume upload failed")
            return

        logging.info("Indeed resume update completed")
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
