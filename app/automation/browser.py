import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchDriverException

from app.utils.logger import logger


BASE_DIR = Path(__file__).resolve().parents[2]

DRIVER_NAME = (
    "chromedriver.exe" if os.name == "nt"
    else "chromedriver"
)

LOCAL_DRIVER_PATH = BASE_DIR / "drivers" / DRIVER_NAME


def create_driver():

    driver = None

    try:

        logger.info("Initializing Chrome browser")

        configured_path = os.getenv("SE_CHROMEDRIVER")

        # Method 1: Environment variable
        if configured_path:

            driver_path = Path(configured_path).expanduser()

            if not driver_path.is_file():
                raise FileNotFoundError(
                    f"Configured ChromeDriver not found: {driver_path}"
                )

            logger.info("Using configured ChromeDriver")

            service = Service(
                executable_path=str(driver_path.resolve())
            )

            driver = webdriver.Chrome(service=service)

        # Method 2: Local ChromeDriver
        elif LOCAL_DRIVER_PATH.is_file():

            logger.info("Using local ChromeDriver")

            service = Service(
                executable_path=str(LOCAL_DRIVER_PATH)
            )

            driver = webdriver.Chrome(service=service)

        # Method 3: Automatic Selenium Manager
        else:

            logger.info("Using automatic Selenium Manager")

            driver = webdriver.Chrome()

        driver.maximize_window()

        driver.set_page_load_timeout(30)

        logger.info(
            "Chrome browser initialized successfully"
        )

        return driver

    except Exception as error:

        logger.exception(
            "Failed to initialize Chrome browser"
        )

        if isinstance(error, NoSuchDriverException):

            logger.error(
                "ChromeDriver unavailable. Check Chrome installation, "
                "network connectivity and Windows security restrictions. "
                "Configure a compatible, permitted ChromeDriver "
                "using the drivers folder or SE_CHROMEDRIVER."
            )

        if driver is not None:

            try:

                driver.quit()

            except Exception:

                logger.exception(
                    "Browser cleanup failed"
                )

        raise


if __name__ == "__main__":

    driver = create_driver()

    try:

        driver.get(
            "https://opensource-demo.orangehrmlive.com/"
        )

        logger.info("Website opened")

        logger.info("Page Title: %s", driver.title)

        logger.info("Current URL: %s", driver.current_url)

        input("Press Enter to close the browser...")

    except Exception:

        logger.exception("Browser testing failed")

    finally:

        driver.quit()

        logger.info("Browser closed")