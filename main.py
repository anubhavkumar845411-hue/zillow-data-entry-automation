# ===========================this is for the setup ==============================
import os
import re
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

# ====================to fetch the requeried details ======================================
responce = requests.get("https://appbrewery.github.io/Zillow-Clone/")
all_content = responce.text
soup = BeautifulSoup(all_content,"html.parser")


all_house_price_title = soup.find_all(name="span" ,class_= "PropertyCardWrapper__StyledPriceLine")
price_list = [price.getText() for price in all_house_price_title]
price_chart = [re.search(r'\$\d+,?\d*', item).group() for item in price_list]

all_info = soup.find_all(name="div",class_="StyledPropertyCardDataArea-dbDWjx")
info_list = [add.getText().strip().replace("\n"," ") for add in all_info]


all_address = soup.find_all(name="address",attrs={"data-test":"property-card-addr"})
address_list = [
    address.get_text()
    .replace("|", "")
    .replace("\n", " ")
    .strip()
    for address in all_address
]

print("\n")
all_links = soup.find_all(name="a",attrs={"data-test":"property-card-link"})
link_list = [links.get("href") for links in all_links]

# ==============================================================================================


driver = webdriver.Chrome(options=chrome_option)
for i in range(len(price_chart)):
    driver.get("https://docs.google.com/forms/d/e/1FAIpQLSd2K_hfU8ESM1T_wGQVktnzfkKK52OfwVopMS31HSXPAC7Atw/viewform?usp=header")

    try:
        all_input = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located(
                (By.XPATH, '//input[@type="text"]')
            )
        )
    except Exception:
        print("Failed on item:", i)
        print("Current URL:", driver.current_url)
        input("Press Enter after inspecting the browser...")
    time.sleep(1)
    all_input[0].send_keys(address_list[i])
    time.sleep(1)
    all_input[1].send_keys(price_chart[i])
    time.sleep(1)
    all_input[2].send_keys(link_list[i])
    time.sleep(1)
    submit_btn = driver.find_element(
        By.XPATH,
        '//span[contains(text(),"Submit")]'
    )
    submit_btn.click()

