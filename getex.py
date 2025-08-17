from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Cấu hình Chrome cho Selenium
chrome_options = Options()
# chrome_options.add_argument("--headless")  # Chạy trong chế độ headless (không giao diện)
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")  # Disable GPU for headless mode

# Đường dẫn đến ChromeDriver
chrome_driver_path = "/home/docutee/Downloads/chromedriver-linux64/chromedriver"  # Thay thế bằng đường dẫn chính xác đến ChromeDriver của bạn

# Set up the ChromeDriver service
service = Service(executable_path=chrome_driver_path)

# Initialize WebDriver with options
driver = webdriver.Chrome(service=service, options=chrome_options)

# Navigate to the desired URL
driver.get("https://uteoj.vn/exercises")  # Thay thế với URL bạn muốn truy cập

# Optionally, wait for the page to load
time.sleep(3)

# Try to find the "Google Login" button and click it
try:
    google_login_button = driver.find_element(By.CLASS_NAME, "google-button")  # Find the button by its class name
    google_login_button.click()  # Click the button
    print("Clicked on the 'Login with Google' button.")
except Exception as e:
    print("Error while clicking the button:", e)

# Optionally, wait for the login process to proceed (you can adjust this depending on what happens next)
time.sleep(3)

# Find the email input field and enter email
try:
    email_input = driver.find_element(By.ID, "identifierId")  # Find the email input field by its ID
    email_input.send_keys("22133045@student.hcmute.edu.vn")  # Replace with your email
    email_input.send_keys(Keys.RETURN)  # Press Enter to proceed to the next step
    print("Entered email and submitted.")
except Exception as e:
    print("Error while entering email:", e)

# Wait for the password input to appear (this is an assumption, you might need to adjust this)
time.sleep(3)

# Find the password input field and enter password
try:
    password_input = driver.find_element(By.NAME, "Passwd")  # Find the password input field by its name attribute
    password_input.send_keys("Quang1!2?3()")  # Replace with your password
    password_input.send_keys(Keys.RETURN)  # Press Enter to submit the form (if needed)
    print("Entered password and submitted.")
except Exception as e:
    print("Error while entering password:", e)

# Optionally, wait for the next step to load (like checking for login success or handling errors)
time.sleep(5)

# Save the page source after clicking the button (for debugging or logging purposes)
with open("after_google_login.html", "w", encoding="utf-8") as file:
    file.write(driver.page_source)

# Close the browser after the task is complete
driver.quit()
