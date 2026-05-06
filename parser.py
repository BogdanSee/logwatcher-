import re
from datetime import datetime

def parse_log_file(filepath):
    events = []

    log_pattern = re.compile(
        r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (INFO|WARNING|ERROR|CRITICAL) (.+)'
    )

    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            match = log_pattern.match(line)
            if match:
                timestamp_str = match.group(1)
                level = match.group(2)
                message = match.group(3)

                timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')

                events.append({
                    'timestamp': timestamp,
                    'level': level,
                    'message': message
                })

    return events


if __name__ == '__main__':
    events = parse_log_file('sample_logs/app.log')
    for e in events:
        print(f"[{e['level']}] {e['timestamp']} - {e['message']}")
