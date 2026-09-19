import os
import sqlite3
import requests
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()
APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK_URL")  # Optional

# Search configuration
LOCATION = "Northampton"
RADIUS_KM = 16  # ~10 miles
KEYWORDS = "part time"
DB_FILE = "seen_jobs.db"


# --- 1. MEMORY SETUP (SQLite) ---
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS seen_jobs (
            id TEXT PRIMARY KEY,
            title TEXT,
            date_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def is_job_seen(job_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT 1 FROM seen_jobs WHERE id = ?", (str(job_id),))
    seen = c.fetchone() is not None
    conn.close()
    return seen


def mark_job_seen(job_id, title):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute(
        "INSERT OR IGNORE INTO seen_jobs (id, title) VALUES (?, ?)",
        (str(job_id), title),
    )
    conn.commit()
    conn.close()


# --- 2. FETCH JOBS ---
def fetch_jobs():
    url = "https://api.adzuna.com/v1/api/jobs/gb/search/1"
    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": 25,
        "what": KEYWORDS,
        "where": LOCATION,
        "distance": RADIUS_KM,
        "part_time": 1,
        "sort_by": "date",
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json().get("results", [])
    print(f"Adzuna API Error: {response.status_code}")
    return []


# --- 3. ALERT DISPATCHER ---
def send_alert(job):
    title = job.get("title")
    company = job.get("company", {}).get("display_name", "Unknown Company")
    location = job.get("location", {}).get("display_name", "Northampton")
    url = job.get("redirect_url")

    s_min = job.get("salary_min")
    s_max = job.get("salary_max")
    if s_min and s_max:
        salary = f"£{int(s_min):,} - £{int(s_max):,}"
    elif s_min:
        salary = f"£{int(s_min):,}+"
    else:
        salary = "Not listed"

    print(f"✨ NEW JOB: {title}")
    print(f"   🏢 {company} | 📍 {location} | 💰 {salary}")
    print(f"   🔗 {url}\n")

    # Send directly to Discord
    if DISCORD_WEBHOOK:
        embed = {
            "title": f"📍 {title}",
            "url": url,
            "description": f"**Company:** {company}\n**Location:** {location}\n**Pay:** {salary}",
            "color": 5814783,  # Purple/Blue
        }
        try:
            requests.post(DISCORD_WEBHOOK, json={"embeds": [embed]})
        except Exception as e:
            print(f"Could not send to Discord: {e}")


# --- 4. MAIN AGENT LOOP ---
def run_agent():
    init_db()
    print("🔎 Checking for new Northampton part-time jobs...")
    jobs = fetch_jobs()

    new_jobs_count = 0
    for job in jobs:
        job_id = job.get("id")
        title = job.get("title")

        # Skip jobs we've already alerted about in previous runs
        if not is_job_seen(job_id):
            send_alert(job)
            mark_job_seen(job_id, title)
            new_jobs_count += 1

    if new_jobs_count == 0:
        print("Everything is up to date. No new listings found right now.")
    else:
        print(f"✅ Alerted for {new_jobs_count} brand-new jobs.")


if __name__ == "__main__":
    run_agent()