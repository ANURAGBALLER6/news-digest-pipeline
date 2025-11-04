# 📰 Automated Weekly News Digest Pipeline

## 📘 Overview
This project automates a **weekly data pipeline** that:
1. **Extracts** news articles from Hacker News (or other sources)
2. **Transforms** and standardizes the data (cleaning, deduplication, date normalization)
3. **Loads** the data into a **local SQLite database** or partitioned CSVs
4. **Delivers** the top 10 articles to recipients using the **Gmail API**

It eliminates manual work, ensures consistency, and supports **scheduled automation** using cron or workflow orchestration tools like **Prefect** or **Airflow**.

---

## 📂 Project Structure

| Folder/File | Description |
|--------------|-------------|
| `scripts/` | Python scripts for each ETL stage |
| `data/` | Stores raw and cleaned CSVs, plus the database |
| `logs/` | Log files for monitoring pipeline runs |
| `recipients.csv` | List of newsletter recipients |
| `credentials/` | Folder containing Gmail API credentials (`credentials.json`) |
| `README.md` | Project documentation |
| `requirements.txt` | Python dependencies |

---

## ⚙️ Setup Instructions

### 1️⃣ Create and Activate Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Set Up Gmail API Credentials
1. Go to [Google Cloud Console](https://console.cloud.google.com/).
2. Enable **Gmail API**.
3. Create **OAuth 2.0 Client ID** credentials.
4. Download the file `credentials.json`.
5. Place it inside:
   ```
   /home/nineleaps/Desktop/NEWS DATA/credentials/credentials.json
   ```

6. Authenticate Gmail once (opens browser for login):
   ```bash
   python scripts/deliver.py --auth
   ```

---

## ▶️ How to Run the Pipeline

### Option 1: Run Entire Pipeline
```bash
python scripts/pipeline.py
```

### Option 2: Run Individual Steps

**1. Extract Articles**
```bash
python scripts/extract.py
```

**2. Transform Data**
```bash
python scripts/transform.py
```

**3. Load into Database / CSV**
```bash
python scripts/load.py
```

**4. Deliver Weekly Digest**
```bash
python scripts/deliver.py
```

---

## 🧠 Scheduling (Automation)

### 🕐 Schedule Weekly (Cron Example - Linux/Mac)
Run every Monday at 9 AM:
```bash
0 9 * * MON cd ~/Desktop/NEWS\ DATA && .venv/bin/python scripts/pipeline.py >> logs/pipeline_log.txt 2>&1
```

### 🪵 Logging
Logs are automatically saved under:
```
logs/pipeline_log.txt
```

**Sample log:**
```
2025-11-03 09:00 | START Extraction
2025-11-03 09:02 | SUCCESS Transformation
2025-11-03 09:03 | SUCCESS Loading
2025-11-03 09:05 | SUCCESS Delivery
2025-11-03 09:05 | PIPELINE RUN COMPLETED
```

---

## 🧩 Pipeline Architecture (ASCII Diagram)

```text
                 ┌────────────────────────┐
                 │   Hacker News / APIs   │
                 └────────────┬───────────┘
                              │
                              ▼
                    ┌────────────────┐
                    │  EXTRACT STEP  │
                    │  extract.py    │
                    └────────────────┘
                              │
                              ▼
                    ┌────────────────┐
                    │ TRANSFORM STEP │
                    │ transform.py   │
                    │ - Clean text   │
                    │ - Parse dates  │
                    │ - Remove dups  │
                    └────────────────┘
                              │
                              ▼
                    ┌────────────────┐
                    │   LOAD STEP    │
                    │   load.py      │
                    │→ SQLite DB     │
                    │  data/news_articles.db
                    └────────────────┘
                              │
                              ▼
                    ┌────────────────┐
                    │  DELIVER STEP  │
                    │  deliver.py    │
                    │→ Gmail API     │
                    │→ recipients.csv│
                    └────────────────┘
                              │
                              ▼
                    ┌──────────────────────┐
                    │  EMAIL INBOX (User)  │
                    │ Weekly News Digest   │
                    │ with Top Articles    │
                    └──────────────────────┘
```

---

## 🧩 Pipeline Architecture (Mermaid Diagram)

```mermaid
flowchart TD

A[📰 News Websites<br>(e.g., BBC, Reuters, Guardian)] --> B[📥 Extract<br><code>extract.py</code><br>Scrape articles → CSV]
B --> C[🧹 Transform<br><code>transform.py</code><br>Clean, deduplicate, normalize dates]
C --> D[💾 Load<br><code>load.py</code><br>Save to SQLite / CSV partitioned by date]
D --> E[📧 Deliver<br><code>deliver.py</code><br>Query top 10 & send via Gmail API]
E --> F[📬 Subscribers<br><code>recipients.csv</code><br>Receive Weekly Digest]

%% Orchestration Layer
subgraph O[⚙️ Orchestration & Monitoring]
    P1[⏰ Schedule weekly (cron / Prefect / Airflow)]
    P2[🪵 Log errors → pipeline_log.txt]
    P3[📈 Track delivery → newsletter_log.txt]
end

B --> O
C --> O
D --> O
E --> O

style A fill:#FFF5E1,stroke:#E2A03A,stroke-width:2px
style B fill:#E8F0FE,stroke:#1A73E8,stroke-width:2px
style C fill:#E6F4EA,stroke:#34A853,stroke-width:2px
style D fill:#FCE8E6,stroke:#EA4335,stroke-width:2px
style E fill:#F3E8FD,stroke:#A142F4,stroke-width:2px
style F fill:#FFF,stroke:#34A853,stroke-width:2px
style O fill:#F1F3F4,stroke:#5F6368,stroke-dasharray: 5 5
```

---

## 🧰 Folder Structure

```
NEWS DATA/
│
├── data/
│   ├── articles_raw.csv
│   ├── articles_clean.csv
│   ├── news_articles.db
│   └── archive/
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── deliver.py
│   └── pipeline.py
│
├── credentials/
│   └── credentials.json
│
├── logs/
│   ├── pipeline_log.txt
│   ├── delivery_log.txt
│
├── recipients.csv
├── requirements.txt
└── README.md
```

---

## 📊 Sample Email Digest

**Subject:** 📰 Your Weekly Tech Digest (Nov 3, 2025)

| Title | Author | Published | URL |
|:------|:--------|:-----------|:----|
| Simple trick to increase coverage: Lying to users about signal strength | tsujamin | 2025-11-03 | [Read more](https://nickvsnetworking.com/simple-trick...) |
| Oxy is Cloudflare’s Rust-based next generation proxy | Garbage | 2025-11-03 | [Read more](https://blog.cloudflare.com/introducing-oxy) |
| Using FreeBSD to make self-hosting fun again | todsacerdoti | 2025-11-03 | [Read more](https://jsteuernagel.de/posts/using-freebsd-to-make-self-hosting-fun-again/) |

---

## 🚀 Future Enhancements

- 📦 Add PostgreSQL / BigQuery integration  
- 🧠 Sentiment analysis or keyword tagging  
- 🌍 Multi-site scraping (BBC, Reuters, The Verge)  
- 📈 Streamlit dashboard for analytics  
- 🕸️ Containerization with Docker + Airflow  

---

## 👨‍💻 Author
**Anurag Kumar Sah**  
📧 anurag.sah@nineleaps.com  
💼 *Data Engineering Project — Automated News Digest Pipeline*  
🗓️ *Completed: November 2025*

---
