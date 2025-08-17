# save_cookies.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time, pickle

chrome_driver_path = "/home/docutee/Downloads/chromedriver-linux64/chromedriver"

chrome_options = Options()
# chrome_options.add_argument("--headless")  # tắt giao diện nếu muốn
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(chrome_driver_path), options=chrome_options)
driver.get("https://uteoj.vn/exercises")

# CHỜ BẠN ĐĂNG NHẬP THỦ CÔNG QUA GOOGLE (5 phút)
print("Please login manually. You have 1 minutes...")
time.sleep(60)

# Sau khi login thành công, lưu cookie
with open("cookies.pkl", "wb") as f:
    pickle.dump(driver.get_cookies(), f)

print("Cookies saved.")
driver.quit()
