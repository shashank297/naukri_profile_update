import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import LOGIN_URL, PROFILE_URL, PROFILE_WAIT
from utils.debug import DebugUtil
import constants


class LoginService:
    def __init__(self, driver, username: str, password: str):
        self.driver = driver
        self.username = username
        self.password = password

    def login(self) -> bool:
        try:
            self.driver.get(LOGIN_URL)
            wait = WebDriverWait(self.driver, 30)

            user = wait.until(
                EC.presence_of_element_located((By.ID, "usernameField"))
            )
            pwd = self.driver.find_element(By.ID, "passwordField")

            user.clear()
            user.send_keys(self.username)

            pwd.clear()
            pwd.send_keys(self.password)

            self.driver.execute_script(
                "arguments[0].click();",
                self.driver.find_element(By.XPATH, "//button[@type='submit']")
            )

            time.sleep(8)
            self.driver.get(PROFILE_URL)
            time.sleep(PROFILE_WAIT)

            return "profile" in self.driver.current_url.lower()

        except Exception:
            DebugUtil.save(self.driver, "login_failed")
            return False
