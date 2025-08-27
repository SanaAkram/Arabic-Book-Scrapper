import time
import requests
from bs4 import BeautifulSoup
from docx import Document

BASE_URL = "https://shamela.ws/book/11788/{page}#p1"
headers = {"User-Agent": "Mozilla/5.0"}

page_num = 1
existing_pages = set()

doc = Document()

while True:
    url = BASE_URL.format(page=page_num)
    print(f"Fetching: {url}")

    try:
        time.sleep(5)  # polite delay
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()  # trigger exception for HTTP errors
    except requests.exceptions.RequestException as e:
        print(f"⚠ Connection error on page {page_num}: {e}")
        print("Retrying in 30 seconds...")
        time.sleep(30)
        continue  # retry the same page without losing progress

    soup = BeautifulSoup(resp.text, "html.parser")
    div_content = soup.find("div", class_="nass margin-top-10")
    if not div_content:
        print("No more content found. Ending scrape.")
        break  # end of book

    # Avoid repeating pages
    if page_num in existing_pages:
        print("Repeated page detected. Stopping.")
        break
    existing_pages.add(page_num)

    paragraphs = []
    capture = False
    for p in div_content.find_all("p"):
        if p.find("span", id="p1"):
            capture = True
        if capture:
            text = p.get_text(separator=" ", strip=True)
            if text:
                paragraphs.append(text)

    if paragraphs:
        doc.add_heading(f"Page {page_num}", level=1)
        for para in paragraphs:
            doc.add_paragraph(para)
        doc.add_page_break()

    page_num += 1

# Save only if something was scraped
if existing_pages:
    filename = "shamela_extracted_pages.docx"
    doc.save(filename)
    print(f"✅ Saved '{filename}' with {len(existing_pages)} pages extracted.")
else:
    print("No content found or incorrect selectors.")
