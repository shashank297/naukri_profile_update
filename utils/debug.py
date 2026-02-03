import logging

log = logging.getLogger(__name__)

class DebugUtil:
    @staticmethod
    def save(driver, name):
        try:
            driver.save_screenshot(f"{name}.png")
            with open(f"{name}.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)
            log.info(f"Saved debug: {name}.png / {name}.html")
        except Exception:
            pass
