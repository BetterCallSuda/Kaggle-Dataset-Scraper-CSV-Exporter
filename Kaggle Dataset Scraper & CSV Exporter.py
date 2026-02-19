import time
import csv
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# ---------------- SETUP ----------------

chrome_options = Options()
chrome_options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=chrome_options)

# ---------------- PARAMETERS ----------------

SEARCH_QUERY = "machine learning"
MAX_RESULTS = 10

# ---------------- OPEN KAGGLE ----------------

driver.get("https://www.kaggle.com/datasets")

time.sleep(3)

# ---------------- SEARCH ----------------

search_box = driver.find_element(By.XPATH, "//input[@placeholder='Search datasets']")
search_box.send_keys(SEARCH_QUERY)
search_box.send_keys(Keys.RETURN)

time.sleep(5)

# ---------------- SCRAPE DATA ----------------

datasets = driver.find_elements(By.CSS_SELECTOR, "div.sc-gYhGon")

data = []

for dataset in datasets[:MAX_RESULTS]:
    try:
        title = dataset.find_element(By.TAG_NAME, "h6").text
    except:
        title = "N/A"

    try:
        author = dataset.find_element(By.CSS_SELECTOR, "span.sc-hHLeRK").text
    except:
        author = "N/A"

    try:
        votes = dataset.find_element(By.CSS_SELECTOR, "span.sc-dnqmqq").text
    except:
        votes = "N/A"

    try:
        description = dataset.find_element(By.TAG_NAME, "p").text
    except:
        description = "N/A"

    data.append({
        "Title": title,
        "Author": author,
        "Votes": votes,
        "Description": description
    })

# ---------------- SAVE TO CSV ----------------

df = pd.DataFrame(data)
df.to_csv("kaggle_datasets.csv", index=False)

print("Scraping complete. Data saved to kaggle_datasets.csv")

driver.quit()
