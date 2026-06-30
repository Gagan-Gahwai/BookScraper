# 📚 BookScraper

A Python web scraping project developed as part of the CodeVeda Internship.

## 📌 Project Overview

This project scrapes book information from the "Books to Scrape" website using Python.

The scraper extracts:

- Book Title
- Price
- Availability
- Rating

The data is stored in:

- CSV
- JSON

## 🛠 Technologies Used

- Python
- requests
- BeautifulSoup
- pandas

## Features

- Scrapes all 50 pages
- Extracts 1000 books
- Saves data into CSV
- Saves data into JSON
- Handles Pagination

## Folder Structure

```
BookScraper/
│
├── data/
│   ├── books.csv
│   └── books.json
│
├── scraper.py
├── requirements.txt
├── README.md
```

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python scraper.py
```

## Output

- books.csv
- books.json

## Author

Gagan Gahwai
