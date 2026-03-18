LogScribe: High-Performance Log Analytics Dashboard
LogScribe is a full-stack web application designed to transform unstructured server log data into actionable business intelligence. By leveraging Python's data processing libraries and a RESTful Flask API, it provides real-time visualization of server health, traffic patterns, and potential security threats.

🚀 Key Features
Automated Log Parsing: Uses high-efficiency Regular Expressions (Regex) to ingest "Extended Log Format" data.

Big Data Ready: Utilizes Pandas to aggregate and analyze datasets containing over 1 million records with sub-second latency.

Interactive Visualizations: Features a dynamic dashboard with Chart.js, displaying:

HTTP Status Distribution: Monitor error rates (404s, 500s) at a glance.

Traffic Trends: Track request volume over time to identify peak usage.

Resource Mapping: Identify the top 5 most requested endpoints.

🛠️ Tech Stack
Backend: Python 3.x, Flask (REST API)

Data Science: Pandas, Re

Frontend: JavaScript (ES6+), Chart.js, HTML5, CSS3

Dataset: Synthetic Apache Server Logs (Synthetic Apache Format)

📂 Project Structure
Plaintext
LogScribe/
├── data/
│   └── logfiles.log      # Raw log data (Input)
├── static/
│   └── script.js         # API Fetching & Charting Logic
├── templates/
│   └── index.html        # Dashboard UI
├── analyzer.py           # Regex Parsing & Pandas Engine
└── app.py                # Flask Server & API Routes
⚙️ How It Works
1. The Ingestion Engine (analyzer.py)
The system employs a Regex pattern to extract critical metadata from unstructured strings, ignoring non-essential browser headers to optimize memory usage:

Python
# The Core Logic
LOG_PATTERN = r'^(\S+) - - \[([\w:/]+\s[+\-]\d{4})\] "(\S+)\s?(\S+)?\s?(\S+)?" (\d{3}) (\d+|-)'
2. The Data Pipeline
Step 1: Flask triggers the analyzer to read the .log file.

Step 2: Pandas creates a DataFrame and performs value_counts() on HTTP statuses and URLs.

Step 3: Data is converted to a JSON object and served via the /api/data endpoint.

Step 4: The Frontend fetches the JSON and renders it into interactive canvas elements.

🚦 Getting Started
Prerequisites
Python 3.10+

Pandas & Flask

Installation
Clone the repository:

Bash
git clone https://github.com/yourusername/logscribe.git
cd logscribe
Install Dependencies:

Bash
pip install flask pandas
Run the Application:

Bash
python app.py
View the Dashboard: Navigate to http://127.0.0.1:5000 in your browser.
