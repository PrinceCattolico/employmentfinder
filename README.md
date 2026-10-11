# 📍 Northampton Part-Time Job Scout Agent

An autonomous, cloud-hosted job scouting agent that monitors new part-time employment opportunities around **Northampton, UK**. 

Powered by the **Adzuna Developer API**, lightweight **SQLite memory**, and **GitHub Actions**, this agent runs entirely in the cloud without requiring your computer to stay on, delivering instant alert cards straight to your **Discord** channel.

---

## ✨ Features

- **🎯 Hyper-Local Targeting:** Queries listings specifically within a 16km (~10 mile) radius of Northampton (covering Town Centre, Brackmills, Swan Valley, Grange Park, etc.).
- **🧠 Persistent Memory (De-duplication):** Tracks seen listings in a lightweight SQLite database (`seen_jobs.db`), ensuring you **never** get alerted about the same job twice.
- **📱 Instant Discord Alerts:** Delivers formatted embeds with job title, company name, salary estimates, area, and direct one-click application links.
- **☁️ 100% Serverless & Free:** Automated via GitHub Actions. Runs on a cron schedule every morning at 10:00 AM UK time completely free of charge.

---

## 🏗️ Architecture

[Adzuna UK API]
│ (Fetch Part-Time Listings)
▼
[agent.py] ─── Checks ───► [seen_jobs.db] (SQLite Memory)
│
├─ (If Job is New) ──► Post Embed to [Discord Webhook]
└─ (Update DB) ──► Auto-commit back to GitHub

---

## 🛠️ Tech Stack

- **Language:** Python 3.11+
- **Data Source:** [Adzuna UK Developer API](https://developer.adzuna.com/)
- **Database:** SQLite3
- **Automation / CI/CD:** GitHub Actions
- **Notifications:** Discord Webhooks

---

## 📁 Project Structure

```text
├── .github/
│   └── workflows/
│       └── daily.yml        # Cloud scheduler (runs daily at 10:00 AM UK)
├── agent.py                 # Core agent logic & API fetcher
├── seen_jobs.db             # SQLite database storing recorded job IDs
├── run.bat                  # Local Windows runner (optional)
├── .env                     # Local environment keys (never committed)
└── README.md                # Project documentation
