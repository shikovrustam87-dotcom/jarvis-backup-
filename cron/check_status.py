import json

# Read the jobs.json file - it's in a custom format with line numbers
with open('C:/Users/Пользователь/AppData/Local/hermes/cron/jobs.json', 'r', encoding='utf-8') as f:
    content = f.read()

# Parse the custom format (line_number|json_content)
lines = content.strip().split('\n')
statuses = {}
for line in lines:
    if '|' in line:
        parts = line.split('|', 1)
        json_str = parts[1]
        try:
            job = json.loads(json_str)
            status = job.get('status', 'unknown')
            statuses[status] = statuses.get(status, 0) + 1
        except json.JSONDecodeError:
            pass

print("Statuses found:")
for status, count in sorted(statuses.items()):
    print(f"  {status}: {count}")