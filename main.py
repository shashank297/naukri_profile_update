import logging
import constants
from core.driver import DriverFactory
from core.login import LoginService
from core.headline import HeadlineUpdater
from core.resume import ResumeUploader
import time

import sys
import portalocker

lock_file = "naukri.lock"
lock = open(lock_file, "w")

logging.basicConfig(level=logging.INFO, format="%(asctime)s : %(message)s")

try:
    portalocker.lock(lock, portalocker.LOCK_EX | portalocker.LOCK_NB)
except:
    sys.exit(0)

def main():
    logging.info("Starting Naukri automation")
    driver = DriverFactory.create()

    try:
        login = LoginService(driver, constants.USERNAME, constants.PASSWORD)
        if not login.login():
            logging.error("Login failed, aborting run")
            return

        HeadlineUpdater(driver).update()

        if constants.RESUME_PATH:
            uploader = ResumeUploader(driver, constants.RESUME_PATH)

            uploaded = uploader.upload()
            if not uploaded:
                logging.error("Resume upload failed")
                return

            confirmed = uploader.confirm()
            if not confirmed:
                logging.warning("Resume uploaded but confirmation step skipped")


    finally:
        # time.sleep(20)
        driver.quit()


if __name__ == "__main__":
    main()
