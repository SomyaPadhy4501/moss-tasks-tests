# Moss Tasks API tests

A small script that tests the Moss Tasks API. A task gives an AI agent a goal, and the agent works on it in a cloud browser. The script runs 5 tests, then writes what happened to `results/tasks.md`.

## Tests

0. Free checks: a task that doesn't exist, and a wrong request
1. An easy fact from Wikipedia
2. A tiny budget ($0.01)
3. A page that doesn't exist
4. Two tasks at once
5. Cancel a task after 15 seconds

## How to run

1. Make a `.env` file in this folder:

   ```
   MOSS_PROJECT_ID=your-project-id
   MOSS_PROJECT_KEY=your-project-key
   ```

2. Set up Python (once):

   ```
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install requests python-dotenv
   ```

3. Run it:

   ```
   .\.venv\Scripts\python.exe tasks_test.py
   ```

A full run takes a few minutes and costs about $0.30 in Moss credits.

## Results

See [results/tasks.md](results/tasks.md).
