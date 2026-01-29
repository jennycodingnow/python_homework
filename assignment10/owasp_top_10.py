#Task 6: Scraping Structured Data
#Extract the top 10 security risks reported 

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import csv
# import pandas as pd



options = webdriver.ChromeOptions()
options.add_argument('--headless')  # Enable headless mode
options.add_argument('--disable-gpu')  # Optional, recommended for Windows
options.add_argument('--window-size=1920x1080')  # Optional, set window size

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()),options=options)

try: 
    driver.get("https://owasp.org/www-project-top-ten/")


    # Different methods to locate the "OWASP Top Ten 2025" link
    # top10_elements_link = driver.find_elements(By.LINK_TEXT, "OWASP Top Ten 2025")
    # top10_elements_link = driver.find_elements(By.XPATH, , "Top Ten 2025")
    # top10_elements_link = driver.find_elements(By.XPATH, '//a[contains(text(), "OWASP Top 2025")]')
    # top10_elements_link = driver.find_elements(By.PARTIAL_LINK_TEXT, "OWASP Top 2025")


    top10_elements_link = driver.find_elements(By.XPATH, '//a[contains(@href, "Top10/2025")]')
    if not top10_elements_link:
        raise RuntimeError("Top 10 link not found")
    
    href = top10_elements_link[0].get_attribute("href")
    driver.get(href) 
    top_102025_list = driver.find_element(By.ID, "top-102025-list")

    top10_items = top_102025_list.find_elements(By.XPATH, "following-sibling::ol[1]/li/a")
    results = []
    for link in top10_items:
        title = link.text.strip()
        url = link.get_attribute("href")
        if title and url: 
            results.append({"Title": title,"Link": url})
            print(f"{title}: {url}")

    #Using csv module to save to csv
    with open('owasp_top_10.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Link"])
        for link in results:
            writer.writerow([link["Title"], link["Link"]])
    print("\nData saved to owasp_top_10.csv successfully.")

    # Using pandas to create a dataframe and save to csv
    # df = pd.DataFrame(results)
    # print(df)
    # df.to_csv('owasp_top_10.csv', index=False)
    # print("\nData saved to owasp_top_10.csv successfully.")


except Exception as e:
    print("couldn't get the web page")
    print(f"Exception: {type(e).__name__} {e}")
finally:
    driver.quit()
