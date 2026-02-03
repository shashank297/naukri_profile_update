import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.debug import DebugUtil

class HeadlineUpdater:
    def __init__(self, driver):
        self.driver = driver

    def update(self) -> bool:
        try:
            wait = WebDriverWait(self.driver, 25)

            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#lazyResumeHead")))
            self.driver.execute_script(
                "arguments[0].click();",
                self.driver.find_element(By.CSS_SELECTOR, "#lazyResumeHead .edit")
            )

            editor = wait.until(EC.visibility_of_element_located((By.ID, "resumeHeadlineTxt")))
            current = editor.get_attribute("value") or ""
            new = current[:-1] if current.endswith(".") else current + "."

            self.driver.execute_script("""
                arguments[0].focus();
                arguments[0].value = arguments[1];
                arguments[0].dispatchEvent(new Event('input',{bubbles:true}));
                arguments[0].dispatchEvent(new Event('change',{bubbles:true}));
            """, editor, new)

            time.sleep(0.5)
            self.driver.execute_script(
                "arguments[0].click();",
                self.driver.find_element(By.XPATH, "//button[@type='submit']")
            )

            return True

        except Exception:
            DebugUtil.save(self.driver, "headline_failed")
            return False
