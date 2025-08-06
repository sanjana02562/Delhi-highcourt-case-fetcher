# 🏛️ Delhi High Court Case Fetcher – Internship Task

This is a Flask-based mini web application that simulates fetching Delhi High Court case details using user inputs like:

- **Case Type**
- **Case Number**
- **Filing Year**

It displays mock case data to demonstrate form submission, data processing, and frontend display — suitable for internship/assignment demonstration.

---

## 🖥️ Setup Instructions

### 📦 1. Prerequisites

- Python 3.8 or higher
- `pip` (Python package manager)

### 🛠️ 2. Create Virtual Environment (Optional but Recommended)


python -m venv venv
venv\Scripts\activate     # On Windows
source venv/bin/activate  # On Mac/Linux

### 📥 3. Install Requirements

pip install -r requirements.txt


🚀 Run the Application

python app.py
Then open your browser and visit:
http://localhost:5000
🧪 Test Data (Mock)
You can try the following input to see a working result:

Case Type: CS

Case Number: 308

Filing Year: 2018

This will return a mock case:

John Doe vs. State of Delhi
Filing Date: 01-01-2018
Next Hearing: 15-08-2025
Download PDF

Any other input will return an error like:

❌ Case not found or structure changed

📁 File Structure

/court_data_fetcher/
├── app.py
├── scraper.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   └── styles.css


✅ Features
Clean and minimal UI

Handles form submission

Displays structured case data

PDF link simulation

Error handling for invalid input

🔚 Notes
No real-time data fetching is performed.

Scraper is mocked for assignment/demo purposes.

Does not require Playwright or other scraping tools.