# multithread_crawl.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time, pickle, threading, json

# Đường dẫn ChromeDriver
chrome_driver_path = "/home/docutee/Downloads/chromedriver-linux64/chromedriver"

# Load cookies từ file
def load_cookies(driver, cookies_file="cookies.pkl"):
    with open(cookies_file, "rb") as f:
        cookies = pickle.load(f)
    for cookie in cookies:
        driver.add_cookie(cookie)

# Cấu trúc bài toán
class Problem:
    def __init__(self, title, link, content=None, categories=None, difficulty=None,
                 number_participants=0, number_solved=0, course=None, point=0):
        self.title = title
        self.link = link
        self.content = content
        self.categories = categories or []
        self.difficulty = difficulty
        self.number_participants = number_participants
        self.number_solved = number_solved
        self.course = course
        self.point = point

# Thread function
def crawl_range(start_idx, end_idx, thread_id):
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(chrome_driver_path), options=chrome_options)
    driver.get("https://uteoj.vn/exercises")
    time.sleep(3)
    load_cookies(driver)
    driver.refresh()
    time.sleep(3)

    problems = []

    for i in range(start_idx, end_idx):
        try:
            driver.get(f"https://uteoj.vn/exercises?pageSize=1&pageIndex={i}")
            time.sleep(3)

            titleEl = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "exercise-title"))
            ).find_element(By.TAG_NAME, "span")
            title = titleEl.text

            categories = [el.text for el in driver.find_elements(
                By.CSS_SELECTOR, "mat-chip.mat-focus-indicator.mat-primary.mat-standard-chip.ng-star-inserted"
            )]

            course = driver.find_element(By.CLASS_NAME, "mat-column-courseCategoryName") \
                .find_element(By.TAG_NAME, "span").text

            numberSolved = int(driver.find_element(By.CLASS_NAME, "mat-column-completed").text)
            numberParticipants = int(driver.find_element(By.CLASS_NAME, "mat-column-participate").text)
            point = int(driver.find_element(By.CLASS_NAME, "mat-column-point").text)
            difficulty = driver.find_element(By.CLASS_NAME, "mat-column-level") \
                .find_element(By.TAG_NAME, "span").text

            # Xem nội dung chi tiết
            titleEl.click()
            time.sleep(2)
            content = " ".join([
                el.text for el in driver.find_element(By.CLASS_NAME, "textLayer").find_elements(By.TAG_NAME, "span")
            ])
            link = driver.current_url

            problem = Problem(
                title=title, link=link, content=content, categories=categories,
                difficulty=difficulty, number_participants=numberParticipants,
                number_solved=numberSolved, course=course, point=point
            )
            problems.append(problem)
        except Exception as e:
            print(f"[Thread {thread_id}] Error at index {i}: {e}")

    with open(f"problems_thread_{thread_id}.json", "w", encoding="utf-8") as f:
        json.dump([p.__dict__ for p in problems], f, ensure_ascii=False, indent=2)

    print(f"[Thread {thread_id}] Done: {end_idx - start_idx} problems.")
    driver.quit()

# Chạy đa luồng
total = 382  # tổng số bài
batch = 50   # mỗi luồng cào 50 bài

threads = []

for i in range(0, total, batch):
    t = threading.Thread(target=crawl_range, args=(i, i+batch, i//batch))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("All threads done.")
