import shutil
from datetime import datetime, timezone
from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.debug import DebugUtil


class IndeedResumeUploader:
    def __init__(self, driver, resume_path: str):
        self.driver = driver
        self.resume_path = Path(resume_path)

    def upload(self) -> bool:
        try:
            date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            new_name = f"Indeed_resume_{date_str}{self.resume_path.suffix}"
            new_path = self.resume_path.parent / new_name
            shutil.copyfile(self.resume_path, new_path)

            wait = WebDriverWait(self.driver, 20)

            upload_triggers = [
                "//button[contains(.,'Upload resume')]",
                "//button[contains(.,'Replace resume')]",
                "//a[contains(.,'Upload resume')]",
            ]

            for trigger in upload_triggers:
                elements = self.driver.find_elements(By.XPATH, trigger)
                if elements:
                    self.driver.execute_script("arguments[0].click();", elements[0])
                    break

            file_input = wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
            )
            file_input.send_keys(str(new_path.resolve()))

            wait.until(
                EC.any_of(
                    EC.presence_of_element_located((By.XPATH, "//*[contains(.,'Uploaded') or contains(.,'updated')]")),
                    EC.invisibility_of_element_located((By.XPATH, "//input[@type='file']")),
                )
            )
            return True

        except Exception:
            DebugUtil.save(self.driver, "indeed_resume_upload_failed")
            return False
