from collections import Counter

def analyze_events(events, error_threshold=5, window_minutes=5):
    results = {
        'total_events': len(events),
        'by_level': {},
        'top_errors': [],
        'spikes': [],
        'has_critical': False
    }

    # Numara evenimentele pe nivel
    level_counts = Counter(e['level'] for e in events)
    results['by_level'] = dict(level_counts)

    # Verifica daca exista evenimente CRITICAL
    results['has_critical'] = level_counts.get('CRITICAL', 0) > 0

    # Top 5 mesaje de eroare repetate
    error_messages = [e['message'] for e in events if e['level'] == 'ERROR']
    top_errors = Counter(error_messages).most_common(5)
    results['top_errors'] = top_errors

    # Detecteaza spike-uri de erori in fereastra de timp
    error_events = [e for e in events if e['level'] in ('ERROR', 'CRITICAL')]

    for i, event in enumerate(error_events):
        window_errors = []
        for other in error_events:
            diff = abs((other['timestamp'] - event['timestamp']).total_seconds())
            if diff <= window_minutes * 60:
                window_errors.append(other)

        if len(window_errors) >= error_threshold:
            spike_info = {
                'timestamp': event['timestamp'],
                'count': len(window_errors),
                'window_minutes': window_minutes
            }
            if spike_info not in results['spikes']:
                results['spikes'].append(spike_info)

    return results


if __name__ == '__main__':
    from parser import parse_log_file

    events = parse_log_file('sample_logs/app.log')
    results = analyze_events(events)

    print(f"Total evenimente: {results['total_events']}")
    print(f"Pe nivel: {results['by_level']}")
    print(f"Are CRITICAL: {results['has_critical']}")
    print(f"Top erori: {results['top_errors']}")
    print(f"Spike-uri detectate: {len(results['spikes'])}")
    for spike in results['spikes'][:3]:
        print(f"  -> Spike la {spike['timestamp']}: {spike['count']} erori in {spike['window_minutes']} minute")
