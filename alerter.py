import requests
from datetime import datetime


def send_slack_alert(webhook_url, results):
    # Build spike summary text
    spike_text = ''
    for spike in results['spikes'][:3]:
        spike_text += f"• {spike['timestamp']} — {spike['count']} errors in {spike['window_minutes']} minutes\n"

    # Build top errors text
    top_errors_text = ''
    for msg, count in results['top_errors'][:3]:
        top_errors_text += f"• {count}x — {msg}\n"

    # Build the Slack message payload
    payload = {
        "text": "🚨 *LogWatcher Alert — Anomaly Detected!*",
        "attachments": [
            {
                "color": "#ff0000",
                "fields": [
                    {"title": "Total Events", "value": str(results['total_events']), "short": True},
                    {"title": "Errors", "value": str(results['by_level'].get('ERROR', 0)), "short": True},
                    {"title": "Spikes Detected", "value": spike_text or "None", "short": False},
                    {"title": "Top Errors", "value": top_errors_text or "None", "short": False}
                ],
                "footer": f"LogWatcher | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            }
        ]
    }

    # Send HTTP POST to Slack webhook URL
    response = requests.post(webhook_url, json=payload)

    if response.status_code == 200:
        print("Slack alert sent successfully!")
    else:
        print(f"Failed to send alert. Status code: {response.status_code}")


if __name__ == '__main__':
    print("alerter.py loaded successfully.")
    print("To use: call send_slack_alert(webhook_url, results)")
