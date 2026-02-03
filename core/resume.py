import time
import shutil
from pathlib import Path
from datetime import datetime, timezone
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.debug import DebugUtil

class ResumeUploader:
    def __init__(self, driver, resume_path: str):
        self.driver = driver
        self.resume_path = Path(resume_path)

    def upload(self) -> bool:
        try:
            date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            new_name = f"Shashank_resume_{date_str}{self.resume_path.suffix}"
            new_path = self.resume_path.parent / new_name
            shutil.copyfile(self.resume_path, new_path)

            for xp in [
                "//button[contains(., 'Update resume')]",
                "//button[contains(., 'Upload resume')]"
            ]:
                try:
                    self.driver.find_element(By.XPATH, xp).click()
                    break
                except Exception:
                    pass

            time.sleep(1)

            file_input = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
            )
            file_input.send_keys(str(new_path.resolve()))
            return True

        except Exception:
            DebugUtil.save(self.driver, "resume_upload_failed")
            return False

    def confirm(self) -> bool:
        """
        Click Continue ONLY if the modal exists.
        If modal doesn't appear, treat as SUCCESS.
        """
        try:
            wait = WebDriverWait(self.driver, 5)

            # Check if Continue button ever appears
            buttons = self.driver.find_elements(
                By.XPATH, "//button[contains(.,'Continue')]"
            )

            if not buttons:
                # No modal => resume already attached
                return True

            btn = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(.,'Continue')]")
            ))

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'}); arguments[0].click();",
                btn
            )

            return True

        except Exception:
            # ONLY save debug if modal existed but click failed
            DebugUtil.save(self.driver, "resume_continue_failed")
            return False
