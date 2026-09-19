# Arabic-Book-Scrapper

A small Python script that reads an Arabic book from [shamela.ws](https://shamela.ws) page by page and writes the whole thing into a single Word document (`.docx`), one heading per page.

## What it does

- Walks through a Shamela book sequentially (`/book/<book-id>/<page>`), starting at page 1.
- Extracts only the main text block of each page (the `div.nass` content, starting at the `#p1` marker) and drops navigation and other page chrome.
- Appends every page to a Word document as `Page N` (Heading 1) followed by its paragraphs, with a page break after each page.
- Stops automatically when a page has no content (end of the book) or a page repeats.
- Saves the result as `shamela_extracted_pages.docx`.

## How it works

```
BASE_URL (book id + {page})
      │  GET, 5 s polite delay between requests
      ▼
BeautifulSoup parses HTML ──► find div.nass ──► collect <p> text from the #p1 marker on
      │
      ▼
python-docx Document ──► add_heading("Page N") + paragraphs + page break
      │
      ▼
shamela_extracted_pages.docx
```

Network errors do not lose progress: the script waits 30 seconds and retries the *same* page.

## Stack

| Purpose | Library |
|---|---|
| HTTP | `requests` |
| HTML parsing | `beautifulsoup4` |
| Word output | `python-docx` |

Python 3.8+.

## Install

```bash
git clone https://github.com/SanaAkram/Arabic-Book-Scrapper.git
cd Arabic-Book-Scrapper

python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install requests beautifulsoup4 python-docx
```

## Run

```bash
python shamela.py
```

`shamela_extracted_pages.docx` is created in the current folder when the book ends.

### Scraping a different book

Change the book id in `BASE_URL` at the top of `shamela.py`:

```python
BASE_URL = "https://shamela.ws/book/11788/{page}#p1"   # 11788 = the book id from the Shamela URL
```

A book's id is the number in its Shamela URL (`https://shamela.ws/book/<id>`).

## Notes

- The 5-second delay between pages is deliberate — keep it, and respect the site's terms of use and the copyright of the books you download.
- The selectors (`div.nass`, `span#p1`) match Shamela's current markup; if the site changes its HTML the script will print "No content found or incorrect selectors."
