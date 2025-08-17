# %%
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# %%
import json


class Problem:
    def __init__(self, title, link, content=None, categories=None, difficulty=None, number_participants=0, number_solved=0, course=None, point=0):
        self.title = title
        self.link = link
        self.content = content
        self.categories = categories if categories is not None else []
        self.difficulty = difficulty
        self.number_participants = number_participants
        self.number_solved = number_solved
        self.course = course
        self.point = point

    def __str__(self):
        return f"Title: {self.title}, Link: {self.link}, Content: {self.content}, Categories: {self.categories}, Difficulty: {self.difficulty}, Number of Participants: {self.number_participants}, Number of Solved: {self.number_solved}, Course: {self.course}, Point: {self.point}"


# %%
def crawl_uteoj(startIndex, endIndex, json_number, username, password):
    # Cấu hình Chrome cho Selenium
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Chạy trong chế độ headless (không giao diện)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")  # Disable GPU for headless mode
    # chrome_options.add_argument(f"--user-data-dir=/tmp/chrome_profile_{json_number}")
    # chrome_options.add_argument("--headless")


    # Đường dẫn đến ChromeDriver
    chrome_driver_path = "./chromedriver"  # Thay thế bằng đường dẫn chính xác đến ChromeDriver của bạn

    # Set up the ChromeDriver service
    service = Service(executable_path=chrome_driver_path)

    # Initialize WebDriver with options
    driver = webdriver.Chrome(service=service, options=chrome_options)


    # %%
    # Navigate to the desired URL
    driver.get("https://uteoj.vn/exercises")  # Thay thế với URL bạn muốn truy cập


    # Optionally, wait for the page to load
    time.sleep(3) # Thay thế với URL bạn muốn truy cập

    try:
        # Wait for the login button to be presen
        input_username_element = driver.find_element(By.ID, "username")  # Find the button by its ID
        input_username_element.click()  # Click the button
        input_username_element.send_keys(username)
        # Enter the password
        input_password_element = driver.find_element(By.ID, "mat-input-1")
        input_password_element.send_keys(password)
        
        input_password_element.send_keys(Keys.RETURN)  # Find the button by its ID    
    except Exception as e:
        print("Error while clicking the button:", e)

    time.sleep(3)



    # %%
    # # Try to find the "Google Login" button and click it
    # try:
    #     google_login_button = driver.find_element(By.ID, "username")  # Find the button by its class name

    #     google_login_button.click()  # Click the button
    #     print("Clicked on the 'Login with Google' button.")
    # except Exception as e:
    #     print("Error while clicking the button:", e)

    # # Optionally, wait for the login process to proceed (you can adjust this depending on what happens next)
    # time.sleep(3)

    # # %%
    # # Find the email input field and enter email
    # try:
    #     email_input = driver.find_element(By.ID, "identifierId")  # Find the email input field by its ID
    #     email_input.send_keys(email)  # Replace with your email
    #     email_input.send_keys(Keys.RETURN)  # Press Enter to proceed to the next step
    #     print("Entered email and submitted.")
    # except Exception as e:
    #     print("Error while entering email:", e)

    # # Wait for the password input to appear (this is an assumption, you might need to adjust this)
    # time.sleep(3)

    # # %%
    # # Find the password input field and enter password
    # try:
    #     password_input = driver.find_element(By.NAME, "Passwd")  # Find the password input field by its name attribute
    #     password_input.send_keys(password)  # Replace with your password
    #     password_input.send_keys(Keys.RETURN)  # Press Enter to submit the form (if needed)
    #     print("Entered password and submitted.")
    # except Exception as e:
    #     print("Error while entering password:", e)

    # # Optionally, wait for the next step to load (like checking for login success or handling errors)
    # time.sleep(3)

    file_name = f"problems{json_number}.json"

    # Nếu file chưa có thì tạo mới
    if not os.path.exists(file_name):
        with open(file_name, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=4)

    # Chờ sau đăng nhập hoặc gì đó nếu cần
    # time.sleep(60)

    # Vòng lặp chính
    for i in range(startIndex, endIndex):
        try:
            driver.get(f"https://uteoj.vn/exercises?pageSize=1&pageIndex={i}")
            time.sleep(3)

            div_element = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "exercise-title"))
            )
            titleElement = div_element.find_element(By.TAG_NAME, "span")
            title = titleElement.text

            categoriesElement = driver.find_elements(By.CSS_SELECTOR,
                "mat-chip.mat-focus-indicator.mat-primary.mat-standard-chip.ng-star-inserted")
            categories = [category.text for category in categoriesElement]

            courseElement = driver.find_element(By.CLASS_NAME,
                "mat-cell.cdk-column-courseCategoryName").find_element(By.TAG_NAME, "div").find_element(By.TAG_NAME, "span")
            course = courseElement.text

            numberSolved = int(driver.find_element(By.CLASS_NAME,
                "mat-cell.cdk-column-completed").text)

            numberParticipants = int(driver.find_element(By.CLASS_NAME,
                "mat-cell.cdk-column-participate").text)

            point = int(driver.find_element(By.CLASS_NAME,
                "mat-cell.cdk-column-point").text)

            difficulty = driver.find_element(By.CLASS_NAME,
                "mat-cell.cdk-column-level").find_element(By.TAG_NAME,
                "app-exercise-level").find_element(By.TAG_NAME, "span").text

            titleElement.click()
            time.sleep(3)

            contentElements = driver.find_element(By.CLASS_NAME, "textLayer").find_elements(By.TAG_NAME, "span")
            content = " ".join(span.text for span in contentElements)

            link = driver.current_url

            # Tạo object và ghi file
            problem = Problem(title, link, content, categories, difficulty, numberParticipants, numberSolved, course, point)

            with open(file_name, "r+", encoding="utf-8") as file:
                data = json.load(file)
                data.append(problem.__dict__)
                file.seek(0)
                json.dump(data, file, ensure_ascii=False, indent=4)

            print(f"✅ Saved problem {i}: {title}")

        except Exception as e:
            print(f"❌ Error at index {i}: {e}")

    # Kết thúc
    driver.quit()
    print("✅ Finished crawling.")

import threading

if __name__ == "__main__":
    # Define the number of threads
    password = "quang0"
    threads = []

    listUserPass =[ "mainkata0812", "22133064", "nguyennamhy812", "quang0", "quangforwork1203"]

    total = 382  # tổng số bài
    batch = total // len(listUserPass)   # mỗi luồng cào 50 bài

    for i in range(len(listUserPass)):
        username = listUserPass[i]
        thread = threading.Thread(target=crawl_uteoj, args=(i * batch, min((i + 1) * batch, total), i ,username, password))
        threads.append(thread)

    for thread in threads:
        thread.start()
    
    for thread in threads:
        thread.join()

    