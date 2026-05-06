import argparse
import importlib.util
import sys
from analyzer import analyze_events
from alerter import send_slack_alert
from reporter import generate_report


def load_parser():
    # Load parser.py manually to avoid conflict with Python built-in 'parser' module
    spec = importlib.util.spec_from_file_location("log_parser", "./parser.py")
    log_parser = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(log_parser)
    return log_parser


def main():
    # Define command-line arguments
    arg_parser = argparse.ArgumentParser(description='LogWatcher — Automated Log Analyzer')
    arg_parser.add_argument('--log-file', required=True, help='Path to the log file')
    arg_parser.add_argument('--threshold', type=int, default=5, help='Error threshold for spike detection')
    arg_parser.add_argument('--window', type=int, default=5, help='Time window in minutes for spike detection')
    arg_parser.add_argument('--slack-webhook', default=None, help='Slack webhook URL for alerts')
    arg_parser.add_argument('--report-dir', default='reports', help='Directory to save HTML reports')
    args = arg_parser.parse_args()

    print(f"[LogWatcher] Analyzing: {args.log_file}")

    # Step 1: Parse log file
    log_parser = load_parser()
    events = log_parser.parse_log_file(args.log_file)
    print(f"[LogWatcher] Parsed {len(events)} events")

    # Step 2: Analyze events
    results = analyze_events(events, error_threshold=args.threshold, window_minutes=args.window)
    print(f"[LogWatcher] Analysis complete — Spikes found: {len(results['spikes'])}")
    print(f"[LogWatcher] Events by level: {results['by_level']}")

    # Step 3: Send Slack alert if spikes detected and webhook provided
    if results['spikes'] and args.slack_webhook:
        print("[LogWatcher] Spike detected — sending Slack alert...")
        send_slack_alert(args.slack_webhook, results)
    elif results['spikes']:
        print("[LogWatcher] Spike detected! No Slack webhook configured — skipping alert.")

    # Step 4: Generate HTML report
    report_file = generate_report(events, results, output_dir=args.report_dir)
    print(f"[LogWatcher] Done! Report saved to: {report_file}")


if __name__ == '__main__':
    main()
