
from getpass import getpass
from pathlib import Path
from datetime import datetime
from app.automation.browser import create_driver
from app.utils.csv_handler import save_to_csv
from app.utils.logger import logger

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
    WebDriverException
)


BASE_URL = "https://opensource-demo.orangehrmlive.com"


# Capture screenshot when automation fails
def capture_screenshot(driver, current_step):
    if driver is None:
        return None

    try:
        screenshot_dir = Path(__file__).resolve().parents[2] / "screenshots"
        screenshot_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        step_name = current_step.lower().replace(" ", "_")
        screenshot_path = screenshot_dir / f"{step_name}_{timestamp}.png"

        if driver.save_screenshot(str(screenshot_path)):
            logger.info("Screenshot saved: %s", screenshot_path)
            return str(screenshot_path)

        logger.warning("Screenshot could not be saved")
        return None

    except Exception:
        logger.exception("Screenshot capture failed")
        return None


# Open OrangeHRM website
def open_website(driver):

    logger.info("Opening OrangeHRM website")

    driver.get(BASE_URL)

    logger.info("OrangeHRM website opened")


# Login
def login(driver, username, password):

    logger.info("Starting login process")

    wait = WebDriverWait(driver, 15)

    username_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "username")
        )
    )

    username_field.send_keys(username)

    password_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "password")
        )
    )

    password_field.send_keys(password)

    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button[type='submit']")
        )
    )

    login_button.click()

    wait.until(
        EC.any_of(
            EC.url_contains("/dashboard"),
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".oxd-alert-content-text")
            )
        )
    )

    if "/dashboard" not in driver.current_url:

        raise ValueError(
            "Invalid login credentials"
        )

    logger.info("Login successful")


# Navigate to PIM
def navigate_to_pim(driver):

    logger.info("Navigating to PIM section")

    wait = WebDriverWait(driver, 15)

    pim_menu = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[normalize-space()='PIM']")
        )
    )

    pim_menu.click()

    wait.until(
        EC.url_contains("/pim/viewEmployeeList")
    )

    logger.info(
        "PIM section opened successfully"
    )


# Add Employee
def add_employee(driver, first_name, last_name, employee_id):

    logger.info("Starting employee creation")

    wait = WebDriverWait(driver, 15)

    add_employee_tab = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Add Employee']")
        )
    )

    add_employee_tab.click()

    wait.until(
        EC.url_contains("/pim/addEmployee")
    )

    logger.info(
        "Add Employee page opened successfully"
    )

    first_name_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "firstName")
        )
    )

    first_name_field.send_keys(first_name)

    last_name_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "lastName")
        )
    )

    last_name_field.send_keys(last_name)

    employee_id_field = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//label[normalize-space()='Employee Id']/../following-sibling::div/input"
            )
        )
    )

    employee_id_field.clear()

    employee_id_field.send_keys(Keys.CONTROL, "a")

    employee_id_field.send_keys(Keys.BACKSPACE)

    employee_id_field.send_keys(employee_id)

    logger.info(
        "Employee details entered successfully"
    )

    save_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Save']")
        )
    )

    save_button.click()

    result = wait.until(
        EC.any_of(
            EC.url_contains("/pim/viewPersonalDetails"),
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    ".oxd-input-field-error-message"
                )
            )
        )
    )

    if result is not True:

        raise ValueError(
            f"Employee creation failed: {result.text}"
        )

    logger.info(
        "Employee created successfully"
    )


# Verify Employee
def verify_employee(driver, first_name, last_name, employee_id):

    logger.info("Starting employee verification")

    wait = WebDriverWait(driver, 15)

    employee_list_tab = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Employee List']")
        )
    )

    employee_list_tab.click()

    wait.until(
        EC.url_contains("/pim/viewEmployeeList")
    )

    logger.info(
        "Employee List page opened successfully"
    )

    employee_id_field = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//label[normalize-space()='Employee Id']/../following-sibling::div/input"
            )
        )
    )

    employee_id_field.clear()

    employee_id_field.send_keys(employee_id)

    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Search']")
        )
    )

    search_button.click()

    logger.info(
        "Searching employee with ID: %s",
        employee_id
    )

    def find_matching_employee(driver):

        try:

            rows = driver.find_elements(
                By.CSS_SELECTOR,
                ".oxd-table-body .oxd-table-row"
            )

            for row in rows:

                cells = row.find_elements(
                    By.CSS_SELECTOR,
                    ".oxd-table-cell"
                )

                if len(cells) >= 4:

                    actual_id = cells[1].text.strip()

                    actual_first_name = cells[2].text.strip()

                    actual_last_name = cells[3].text.strip()

                    if (
                        actual_id == employee_id
                        and actual_first_name == first_name
                        and actual_last_name == last_name
                    ):

                        return {
                            "employee_id": actual_id,
                            "first_name": actual_first_name,
                            "last_name": actual_last_name
                        }

        except StaleElementReferenceException:

            return False

        return False

    employee_data = wait.until(
        find_matching_employee,
        message="Employee verification failed"
    )

    logger.info(
        "Employee verified successfully"
    )

    return employee_data


# Extract all employee records
def extract_employees(driver):

    logger.info(
        "Starting employee data extraction"
    )

    wait = WebDriverWait(driver, 15)

    if "/pim/viewEmployeeList" not in driver.current_url:

        navigate_to_pim(driver)

    reset_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Reset']")
        )
    )

    reset_button.click()

    logger.info("Reset button clicked")

    wait.until(
        EC.invisibility_of_element_located(
            (By.CSS_SELECTOR, ".oxd-loading-spinner")
        )
    )

    employee_id_locator = (
        By.XPATH,
        "//label[normalize-space()='Employee Id']/../following-sibling::div/input"
    )

    wait.until(
        lambda driver: driver.find_element(
            *employee_id_locator
        ).get_attribute("value") == ""
    )

    logger.info("Employee ID filter cleared")

    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Search']")
        )
    )

    old_rows = driver.find_elements(
        By.CSS_SELECTOR,
        ".oxd-table-body .oxd-table-row"
    )

    search_button.click()

    if old_rows:

        wait.until(
            EC.staleness_of(old_rows[0])
        )

    wait.until(
        EC.invisibility_of_element_located(
            (By.CSS_SELECTOR, ".oxd-loading-spinner")
        )
    )

    wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".oxd-table-body")
        )
    )

    logger.info("Employee table loaded")

    # Extract table headers
    header_elements = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, ".oxd-table-header .oxd-table-th")
        )
    )

    headers = []

    for header in header_elements:

        headers.append(header.text.strip())

    logger.info("Table Headers: %s", headers)

    # Store all employees
    employees = []

    page_number = 1

    while True:

        rows = driver.find_elements(
            By.CSS_SELECTOR,
            ".oxd-table-body .oxd-table-row"
        )

        logger.info(
            "Extracting page %s",
            page_number
        )

        logger.info(
            "Total rows on current page: %s",
            len(rows)
        )

        if not rows:
            break

        for row in rows:

            cells = row.find_elements(
                By.CSS_SELECTOR,
                ".oxd-table-cell"
            )

            if len(cells) < 8:

                raise ValueError(
                    "Unexpected employee table structure"
                )

            employee_id = cells[1].text.strip()

            first_name = cells[2].text.strip()

            last_name = cells[3].text.strip()

            job_title = cells[4].text.strip()

            employment_status = cells[5].text.strip()

            sub_unit = cells[6].text.strip()

            supervisor = cells[7].text.strip()

            employee = {
                "employee_id": employee_id,
                "first_name": first_name,
                "last_name": last_name,
                "job_title": job_title,
                "employment_status": employment_status,
                "sub_unit": sub_unit,
                "supervisor": supervisor
            }

            employees.append(employee)

        logger.info(
            "Page %s extraction completed",
            page_number
        )

        next_buttons = driver.find_elements(
            By.XPATH,
            "//button[contains(@class,'oxd-pagination-page-item')][.//i[contains(@class,'bi-chevron-right')]]"
        )

        if not next_buttons:

            logger.info(
                "Next Page button not available"
            )

            break

        next_button = next_buttons[0]

        if (
            not next_button.is_enabled()
            or not next_button.is_displayed()
            or next_button.get_attribute("aria-disabled") == "true"
        ):

            logger.info("Last page reached")

            break

        old_first_row = rows[0]

        next_button.click()

        wait.until(
            EC.staleness_of(old_first_row)
        )

        wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".oxd-loading-spinner")
            )
        )

        wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, ".oxd-table-body .oxd-table-row")
            )
        )

        page_number += 1

    logger.info(
        "Employee data extraction completed"
    )

    logger.info(
        "Total employees extracted: %s",
        len(employees)
    )

    return employees


# Logout from OrangeHRM
def logout(driver):

    from selenium.common.exceptions import (
        TimeoutException,
        StaleElementReferenceException,
        ElementClickInterceptedException,
        ElementNotInteractableException
    )

    logger.info("Starting logout process")

    wait = WebDriverWait(
        driver,
        15,
        ignored_exceptions=(StaleElementReferenceException,)
    )

    logout_locators = [
        (By.XPATH, "//a[normalize-space()='Logout']"),
        (By.CSS_SELECTOR, "a[href*='/auth/logout']"),
        (
            By.XPATH,
            "//*[contains(@class, 'oxd-userdropdown-link') "
            "and normalize-space()='Logout']"
        )
    ]

    def find_logout_button(browser, clickable=True):

        for locator in logout_locators:

            elements = browser.find_elements(*locator)

            for element in elements:

                try:

                    if element.is_displayed():

                        if not clickable or element.is_enabled():
                            return element

                except StaleElementReferenceException:
                    continue

        return False

    max_attempts = 3

    for attempt in range(1, max_attempts + 1):

        logger.info(
            f"Logout attempt {attempt}/{max_attempts}"
        )

        try:

            if "/auth/login" not in driver.current_url:

                if not find_logout_button(driver, clickable=False):

                    user_dropdown = wait.until(
                        EC.element_to_be_clickable(
                            (By.CSS_SELECTOR, ".oxd-userdropdown-tab")
                        )
                    )

                    user_dropdown.click()

                    logger.info("User dropdown clicked")

                logout_button = wait.until(find_logout_button)

                logger.info("Logout button detected")

                logout_button.click()

                logger.info("Logout button clicked")

            confirmation_wait = WebDriverWait(driver, 25)

            confirmation_wait.until(
                EC.url_contains("/auth/login")
            )

            confirmation_wait.until(
                EC.visibility_of_element_located(
                    (By.NAME, "username")
                )
            )

            logger.info("Logout successful")

            return

        except (
            TimeoutException,
            StaleElementReferenceException,
            ElementClickInterceptedException,
            ElementNotInteractableException
        ) as error:

            logger.warning(
                f"Logout attempt {attempt} failed: "
                f"{type(error).__name__}"
            )

            if attempt == max_attempts:
                raise

# PART 7 - Reusable automation function
def run_automation(
    username,
    password,
    first_name,
    last_name,
    employee_id
):

    driver = None

    logged_in = False

    current_step = "Input validation"

    result = {
        "success": False,
        "message": "",
        "inserted_employee": None,
        "total_employees": 0,
        "csv_file": None,
        "failed_step": None
    }

    try:

        logger.info("--------------------------------")

        logger.info("Automation started")

        username = username.strip()
        first_name = first_name.strip()
        last_name = last_name.strip()
        employee_id = employee_id.strip()

        if not all([
            username,
            password,
            first_name,
            last_name,
            employee_id
        ]):

            raise ValueError("All fields are required")

        current_step = "Browser initialization"

        driver = create_driver()

        current_step = "Opening website"

        open_website(driver)

        current_step = "Login"

        login(driver, username, password)

        logged_in = True

        current_step = "PIM navigation"

        navigate_to_pim(driver)

        current_step = "Employee creation"

        add_employee(
            driver,
            first_name,
            last_name,
            employee_id
        )

        current_step = "Employee verification"

        employee_data = verify_employee(
            driver,
            first_name,
            last_name,
            employee_id
        )

        result["inserted_employee"] = employee_data

        logger.info(
            "Employee verification completed"
        )

        current_step = "Employee data extraction"

        employees = extract_employees(driver)

        result["total_employees"] = len(employees)

        current_step = "CSV generation"

        save_to_csv(employees)

        result["csv_file"] = "output/employees.csv"

        current_step = "Logout"

        logout(driver)

        logged_in = False

        result["success"] = True

        result["message"] = (
            "Automation completed successfully"
        )

        logger.info(
            "Automation completed successfully"
        )

    except ValueError as error:

        capture_screenshot(driver, current_step)

        logger.error(
            "Automation failed at %s: %s",
            current_step,
            error
        )

        result["message"] = str(error)

        result["failed_step"] = current_step

    except TimeoutException:

        capture_screenshot(driver, current_step)

        logger.exception(
            "Automation timed out at: %s",
            current_step
        )

        result["message"] = (
            f"Automation timed out at {current_step}"
        )

        result["failed_step"] = current_step

    except WebDriverException:

        capture_screenshot(driver, current_step)

        logger.exception(
            "Selenium error at: %s",
            current_step
        )

        result["message"] = (
            f"Browser automation failed at {current_step}"
        )

        result["failed_step"] = current_step

    except Exception:

        capture_screenshot(driver, current_step)

        logger.exception(
            "Unexpected error at: %s",
            current_step
        )

        result["message"] = (
            f"Unexpected error at {current_step}"
        )

        result["failed_step"] = current_step

    finally:

        if driver is not None:

            if logged_in:

                try:

                    logout(driver)

                except Exception:

                    logger.warning(
                        "Could not logout during cleanup",
                        exc_info=True
                    )

            try:

                driver.quit()

                logger.info("Browser closed")

            except Exception:

                logger.exception(
                    "Browser cleanup failed"
                )

                if result["success"]:

                    result["success"] = False

                    result["message"] = (
                        "Automation finished but browser cleanup failed"
                    )

                    result["failed_step"] = "Browser cleanup"

        logger.info(
            "Automation execution finished"
        )

        logger.info("--------------------------------")

    return result


# Terminal testing
if __name__ == "__main__":

    username = input("Enter username: ")

    password = getpass("Enter password: ")

    first_name = input("Enter first name: ")

    last_name = input("Enter last name: ")

    employee_id = input("Enter employee ID: ")

    result = run_automation(
        username,
        password,
        first_name,
        last_name,
        employee_id
    )

    print("\nAutomation Result:")

    print(result)
