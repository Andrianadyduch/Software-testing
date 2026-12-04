import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

def before_scenario(context, scenario):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    if os.path.exists("/usr/bin/chromium"):
        options.binary_location = "/usr/bin/chromium"
        service = Service("/usr/bin/chromedriver")
        context.driver = webdriver.Chrome(
            service=service, options=options
        )
    else:
        context.driver = webdriver.Chrome(options=options)

    context.driver.implicitly_wait(5)


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()