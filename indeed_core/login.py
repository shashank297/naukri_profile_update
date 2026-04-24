from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import INDEED_LOGIN_URL, INDEED_PROFILE_URL
from utils.debug import DebugUtil


class IndeedLoginService:
    def __init__(self, driver, username: str, password: str):
        self.driver = driver
        self.username = username
        self.password = password

    def login(self) -> bool:
        try:
            self.driver.get(INDEED_LOGIN_URL)
            wait = WebDriverWait(self.driver, 30)

            email = wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='email' or @name='__email']"))
            )
            email.clear()
            email.send_keys(self.username)

            self.driver.execute_script(
                "arguments[0].click();",
                self.driver.find_element(By.XPATH, "//button[@type='submit']")
            )

            password = wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='password' or @name='__password']"))
            )
            password.clear()
            password.send_keys(self.password)

            self.driver.execute_script(
                "arguments[0].click();",
                self.driver.find_element(By.XPATH, "//button[@type='submit']")
            )

            wait.until(lambda d: "indeed.com" in d.current_url)
            self.driver.get(INDEED_PROFILE_URL)
            wait.until(EC.url_contains("profile.indeed.com"))
            return True

        except Exception:
            DebugUtil.save(self.driver, "indeed_login_failed")
            return False
