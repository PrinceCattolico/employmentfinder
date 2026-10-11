# 🎯 East Midlands IT Internship Finder Agent

An automated job discovery agent that monitors tech and computing internships across the **UK East Midlands** (Nottingham, Derby, Leicester, Lincoln, Northampton, etc.) and UK remote roles. 

Powered by the **Adzuna UK API**, local **SQLite deduplication**, and **GitHub Actions**, the agent runs autonomously in the cloud every day at **1:00 PM GMT** without requiring your computer to be on.

---

## 🚀 Features

- **📍 Targeted Regional Sourcing:** Focuses on computing, IT, software engineering, cyber security, data, and infrastructure roles within the East Midlands tech hub.
- **🛡️ Smart Deduplication (SQLite):** Maintains a local database (`jobs.db`) of previously seen postings so you are never alerted to the same role twice.
- **☁️ 100% Serverless Automation:** Executes via GitHub Actions cron schedules daily at 1:00 PM GMT—no local server or open terminal needed.
- **🔔 Discord & Terminal Alerts:** Sends rich embeds directly to your Discord channel/phone or outputs clean terminal logs.
- **🔒 Secure Credentials Management:** Uses GitHub Secrets and environment variables to ensure zero API key leakage.

---

## 🛠️ Tech Stack

- **Language:** Python 3.11+
- **Data Source:** [Adzuna UK Jobs API](https://developer.adzuna.com/)
- **Database:** SQLite3
- **Automation / CI/CD:** GitHub Actions
- **Notifications:** Discord Webhooks / Requests

---

## 📂 Project Structure

```text
internship-agent/
│
├── .github/
│   └── workflows/
│       └── daily_finder.yml   # Daily 1:00 PM GMT cloud runner
│
├── config.py                  # Search parameters & candidate preferences
├── fetcher.py                 # Adzuna API client & IT relevance filtering
├── database.py                # SQLite persistence & duplicate checks
├── notifier.py                # Discord webhook / terminal formatting
├── main.py                    # Pipeline orchestrator
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
