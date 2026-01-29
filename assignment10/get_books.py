from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
import re

#Task 1 and 2: Setup

#Task 3: Write a Program to Extract this Data

options = webdriver.ChromeOptions()
options.add_argument('--headless')  # Enable headless mode
options.add_argument('--disable-gpu')  # Optional, recommended for Windows
options.add_argument('--window-size=1920x1080')  # Optional, set window size

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()),options=options)

try:
    driver.get("https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart")

    book_search_results = driver.find_elements(By.CSS_SELECTOR,'li.row.cp-search-result-item')
    
    results = []

    if book_search_results:
        for book in book_search_results:
            title = book.find_element(By.CSS_SELECTOR, 'span.title-content').text

            author_elements = book.find_elements(By.CSS_SELECTOR, 'a.author-link')
            authors_list = [author.text.strip() for author in author_elements]
            authors = '; '.join(authors_list) if authors_list else "Unknown"
        
            publication_el = book.find_element(By.CSS_SELECTOR, 'span.display-info-primary')
            publication_text = publication_el.text.strip()
            format_year = publication_text.split('—')[0].strip()

            results.append({
                'Title': title,
                'Author': authors,
                'Format-Year': format_year
            })
    else:
        print("No book search results found.")

    df = pd.DataFrame(results)
    print(df)

    #Task 4: Write out the Data

    df.to_csv('get_books.csv', index=False)
    print("\nData saved to get_books.csv successfully.")

    with open('get_books.json', 'w', encoding='utf-8') as json_file:
        json.dump(results, json_file, indent=4, ensure_ascii=False)
        print("\nData saved to get_books.json successfully.")

    # Other way is using pandas to save JSON:
    # df.to_json('get_books.json', orient='records', force_ascii=False, indent=4)
    # print("\nData saved to get_books.json successfully.")


except Exception as e:
    print("couldn't get the web page")
    print(f"Exception: {type(e).__name__} {e}")
finally:
    driver.quit()
