from datetime import datetime
import os
import importlib.util

def generate_report(events, results, output_dir='reports'):
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    filename = f"{output_dir}/report_{timestamp}.html"
    os.makedirs(output_dir, exist_ok=True)

    rows = ''
    for e in events:
        color = {
            'INFO': '#d4edda',
            'WARNING': '#fff3cd',
            'ERROR': '#f8d7da',
            'CRITICAL': '#f5c6cb'
        }.get(e['level'], '#ffffff')
        rows += f"""
        <tr style="background-color: {color};">
            <td>{e['timestamp']}</td>
            <td><strong>{e['level']}</strong></td>
            <td>{e['message']}</td>
        </tr>"""

    spike_html = ''
    if results['spikes']:
        spike_html = '<h2 style="color:red;">⚠️ Spikes Detected</h2><ul>'
        for spike in results['spikes'][:5]:
            spike_html += f"<li>{spike['timestamp']} — {spike['count']} errors in {spike['window_minutes']} minutes</li>"
        spike_html += '</ul>'
    else:
        spike_html = '<p style="color:green;">✅ No spikes detected.</p>'

    top_errors_html = '<ul>'
    for msg, count in results['top_errors']:
        top_errors_html += f"<li><strong>{count}x</strong> — {msg}</li>"
    top_errors_html += '</ul>'

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>LogWatcher Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f9f9f9; }}
        h1 {{ color: #333; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th {{ background: #333; color: white; padding: 10px; text-align: left; }}
        td {{ padding: 8px; border-bottom: 1px solid #ddd; }}
        .summary {{ display: flex; gap: 20px; margin: 20px 0; }}
        .card {{ background: white; padding: 20px; border-radius: 8px;
                 box-shadow: 0 2px 4px rgba(0,0,0,0.1); min-width: 120px; text-align: center; }}
        .card h3 {{ margin: 0; font-size: 2em; }}
        .card p {{ margin: 5px 0 0; color: #666; }}
    </style>
</head>
<body>
    <h1>🔍 LogWatcher Report</h1>
    <p>Generated at: <strong>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</strong></p>
    <div class="summary">
        <div class="card"><h3>{results['total_events']}</h3><p>Total Events</p></div>
        <div class="card"><h3 style="color:green">{results['by_level'].get('INFO', 0)}</h3><p>INFO</p></div>
        <div class="card"><h3 style="color:orange">{results['by_level'].get('WARNING', 0)}</h3><p>WARNING</p></div>
        <div class="card"><h3 style="color:red">{results['by_level'].get('ERROR', 0)}</h3><p>ERROR</p></div>
        <div class="card"><h3 style="color:darkred">{results['by_level'].get('CRITICAL', 0)}</h3><p>CRITICAL</p></div>
    </div>
    {spike_html}
    <h2>Top Errors</h2>
    {top_errors_html}
    <h2>All Events</h2>
    <table>
        <tr><th>Timestamp</th><th>Level</th><th>Message</th></tr>
        {rows}
    </table>
</body>
</html>"""

    with open(filename, 'w') as f:
        f.write(html)

    print(f"Report generated: {filename}")
    return filename


if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location("log_parser", "./parser.py")
    log_parser = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(log_parser)

    from analyzer import analyze_events

    events = log_parser.parse_log_file('sample_logs/app.log')
    results = analyze_events(events)
    generate_report(events, results)
