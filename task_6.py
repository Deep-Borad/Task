# Task 6: Log Aggregation + Time Window
# Input Dataset
# logs = [
#    {"timestamp": 1, "event": "click"},
#    {"timestamp": 2, "event": "click"},
#    {"timestamp": 3, "event": "scroll"},
#    {"timestamp": 7, "event": "click"},
#    {"timestamp": 8, "event": "click"}
# ]

# Requirements
# Group events in 5-second windows
# Count events per window


def aggregate_logs(logs, window_size=5):
    results = []
    sorted_logs = sorted(logs, key=lambda x: x['timestamp'])
    
    if not sorted_logs:
        return results

    max_ts = sorted_logs[-1]['timestamp']
    
    for start in range(1, max_ts + 1, window_size):
        end = start + window_size - 1
        window_label = f"{start}-{end}"
        
        window_data = [log for log in sorted_logs if start <= log['timestamp'] <= end]
        
        if window_data:
            aggregation = {"window": window_label}
            for log in window_data:
                event = log['event']
                aggregation[event] = aggregation.get(event, 0) + 1
            results.append(aggregation)
            
    return results

logs = [
    {"timestamp": 1, "event": "click"},
    {"timestamp": 2, "event": "click"},
    {"timestamp": 3, "event": "scroll"},
    {"timestamp": 7, "event": "click"},
    {"timestamp": 8, "event": "click"}
]

print(aggregate_logs(logs))
