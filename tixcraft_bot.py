import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from PIL import Image
import pytesseract

class TixcraftBot:
    def __init__(self, price_range, people_count):
        self.price_range = price_range
        self.people_count = people_count
        self.driver = webdriver.Chrome()

    def login(self, account, password):
        self.driver.get("https://tixcraft.com/")
        # 實作登入流程（需依據拓元網頁元素調整）

    def select_ticket(self):
        # 實作選票流程（依據 price_range、people_count 自動選票）
        pass

    def solve_captcha(self):
        captcha_element = self.driver.find_element(By.ID, "captcha_img")
        captcha_element.screenshot("captcha.png")
        captcha_img = Image.open("captcha.png")
        captcha_code = pytesseract.image_to_string(captcha_img).strip()
        return captcha_code

    def submit_order(self, captcha_code):
        self.driver.find_element(By.ID, "captcha_input").send_keys(captcha_code)
        self.driver.find_element(By.ID, "submit_button").click()

    def run(self, account, password):
        self.login(account, password)
        self.select_ticket()
        captcha_code = self.solve_captcha()
        self.submit_order(captcha_code)
        # 可根據回應判斷是否成功

if __name__ == "__main__":
    bot = TixcraftBot(price_range=(1000, 3000), people_count=2)
    bot.run(account="你的帳號", password="你的密碼")