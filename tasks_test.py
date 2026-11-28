import os
import threading
import time
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()
BASE = os.getenv("MOSS_URL", "https://inference.moss.dev/v1")
AUTH = {"Authorization": f"Bearer {os.environ['MOSS_PROJECT_ID']}:{os.environ['MOSS_PROJECT_KEY']}"}
MANY_PAGES = "Find the population of Paris, Berlin, Madrid and Rome, each from its own Wikipedia page."

os.makedirs("results", exist_ok=True)
report = open("results/tasks.md", "w", encoding="utf-8")
report.write(f"# Moss Tasks API tests\n\nRun at {datetime.now():%Y-%m-%d %H:%M}\n\n")


def run(name, goal, expect, start_url=None, cap=0.10, cancel_after=None):
    print("start:", name)
    body = {"goal": goal, "environment": {"type": "browser"}, "limits": {"max_cost_usd": cap, "max_runtime_seconds": 300}}
    if start_url:
        body["environment"]["start_url"] = start_url
    t0 = time.time()
    r = requests.post(f"{BASE}/tasks", headers=AUTH, json=body)
    task = r.json()
    if r.status_code != 202:
        report.write(f"## {name}\n\nCreate failed: {r.status_code} {r.text}\n\n")
        return
    if cancel_after:
        time.sleep(cancel_after)
        requests.post(f"{BASE}/tasks/{task['id']}/cancel", headers=AUTH)
    for _ in range(150):
        task = requests.get(f"{BASE}/tasks/{task['id']}", headers=AUTH).json()
        if task.get("status") in ("completed", "failed", "cancelled"):
            break
        time.sleep(3)
    queued = "?"
    if task.get("started_at"):
        queued = round((datetime.fromisoformat(task["started_at"]) - datetime.fromisoformat(task["created_at"])).total_seconds(), 1)
    usage = task.get("usage") or {}
    cost = usage.get("cost") or {}
    answer = (task.get("result") or {}).get("output_text")
    report.write(
        f"## {name}\n\n"
        f"- Goal: {goal}\n"
        f"- Expected: {expect}\n"
        f"- Status: **{task.get('status')}** {task.get('error') or ''}\n"
        f"- Answer: {answer}\n"
        f"- Total time: {round(time.time() - t0)} s (waited in queue {queued} s)\n"
        f"- Steps: {usage.get('steps')}, browser seconds: {usage.get('browser_seconds')}, traffic MB: {usage.get('browser_traffic_mb')}\n"
        f"- Cost cap: ${cap}, cost: ${cost.get('total_usd')} (model {cost.get('model_usd')}, browser {cost.get('browser_usd')}, traffic {cost.get('traffic_usd')})\n"
        f"- Task id: {task.get('id')}\n\n"
    )
    report.flush()
    print("done:", name, task.get("status"), cost.get("total_usd"))


r = requests.get(f"{BASE}/tasks/task_00000000000000000000000000000000", headers=AUTH)
bad = requests.post(f"{BASE}/tasks", headers=AUTH, json={"goal": "x", "environment": {"type": "desktop"}, "limits": {"max_cost_usd": 0.01, "max_runtime_seconds": 60}})
report.write(
    "## 0. Free checks\n\n"
    f"- Get a task that doesn't exist: {r.status_code} {r.text}\n"
    f"- Send a wrong environment type: {bad.status_code} {bad.text}\n\n"
)
report.flush()
if r.status_code in (401, 403):
    print("Tasks is not available on this project:", r.status_code, r.text)
    raise SystemExit

run("1. Easy fact", "Who created the Python programming language, and in what year was it first released?",
    "Guido van Rossum, 1991", "https://en.wikipedia.org/wiki/Python_(programming_language)")
run("2. Tiny budget ($0.01)", MANY_PAGES, "Stops with budget_exceeded, close to $0.01", cap=0.01)
run("3. Page that doesn't exist", "When was this company founded, and who founded it?",
    "Says the page doesn't exist", "https://en.wikipedia.org/wiki/Zorblax_Quantum_Toaster_Company")
a = threading.Thread(target=run, args=("4a. Two at once", "Who wrote the novel Dracula?", "Bram Stoker", "https://en.wikipedia.org/wiki/Dracula"))
b = threading.Thread(target=run, args=("4b. Two at once", "What is the capital of Australia?", "Canberra", "https://en.wikipedia.org/wiki/Australia"))
a.start()
b.start()
a.join()
b.join()
run("5. Cancel after 15 s", MANY_PAGES, "Ends cancelled soon after", cancel_after=15)
report.close()
print("Report written to results/tasks.md")
