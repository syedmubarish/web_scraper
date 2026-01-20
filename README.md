# 🏨 Hotel Web Scraper (Learning Project)

This project is a **Python web scraping practice project** built to learn the basics of web scraping using:

* `requests`
* `BeautifulSoup`
* `csv`

The script extracts hotel-related information from a Booking.com search results page and saves it into a CSV file.

⚠️ **Important:** This project is for learning purposes only. Booking.com actively uses anti-bot protection, so the script may not always work reliably.

---

## 📌 Features

The scraper attempts to collect the following details for each hotel:

* Hotel Name
* Price
* Location
* Rating (e.g., Fabulous, Very Good)
* Score (e.g., 8.5)
* Number of Reviews
* Hotel URL
* Saves all data into a CSV file

---

## 🛠️ Technologies Used

* Python 3
* Requests
* BeautifulSoup (bs4)
* CSV module

---

## 📦 Installation

### Clone the repository

```bash
git clone <your-repo-url>
cd <your-project-folder>
```

### Create and activate a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
```

### Install required packages

```bash
pip install requests beautifulsoup4
```

---

## ▶️ How to Run the Script

Run the script from the terminal:

```bash
python scraper.py
```

You will be prompted to enter:

* A Booking.com search results URL
* The filename for the CSV output

### Example

```text
Please enter the url : https://www.booking.com/searchresults...
Please enter the filename you want to save as : hotels
```

### Output

```text
hotels.csv
```

---

## 📄 Output

The script generates a CSV file with the following columns:

```text
Hotel Name | Price | Location | Rating | Score | Reviews | Link
```

---

## ⚠️ Limitations (Very Important)

* Booking.com uses **anti-bot protection**
* You may receive:

  * HTTP `202` status (bot challenge)
  * Incomplete or empty data
* The script uses `requests`, which **cannot execute JavaScript**

Because of this:

* Results are **not guaranteed**
* This project should **not be used in production**

---

## 🎯 Learning Objectives

This project helps practice:

* Making HTTP requests
* Parsing HTML with BeautifulSoup
* Working with CSS selectors and attributes
* Cleaning messy text data
* Writing structured data to CSV
* Handling HTTP status codes

---

## 🚀 Future Improvements

* Switch to **Playwright or Selenium** for JavaScript-rendered pages
* Add error handling for missing fields
* Clean and normalize prices properly
* Add pagination support
* Respect `robots.txt` and scraping ethics

---

## 📚 Disclaimer

This project is created **only for educational purposes** to learn web scraping concepts.
Always review a website’s **Terms of Service** before scraping.

---

## ✨ Author

Built as a learning project by **you**
Happy scraping and learning! 🚀
