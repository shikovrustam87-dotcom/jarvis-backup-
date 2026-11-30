import json
from datetime import datetime

# Read the jobs.json file - standard JSON format
with open('C:/Users/Пользователь/AppData/Local/hermes/cron/jobs.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

jobs = data.get('jobs', [])

# Count completed tasks for today (2026-11-29)
today = datetime(2026, 11, 29).date()
completed_tasks = []
for job in jobs:
    if job.get('status') == 'completed':
        try:
            completed_at_str = job.get('completed_at', '')
            # Handle timezone offset in the string
            if '+03:00' in completed_at_str:
                completed_at_str = completed_at_str.replace('+03:00', '+00:00')
            completed_at = datetime.fromisoformat(completed_at_str)
            completed_tasks.append({
                'id': job.get('id'),
                'completed_at': completed_at,
                'type': job.get('type')
            })
        except Exception as e:
            pass

print(len(completed_tasks))
