from django.shortcuts import render
from .forms import LogFileUploadForm
from collections import defaultdict
from datetime import datetime
import re

def analyze_log_file(request):
    log_counts = {}
    unique_errors = set()
    timestamps = []
    earliest_time = None
    latest_time = None

    if request.method == 'POST':
        form = LogFileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            log_file_instance = form.save()
            file_path = log_file_instance.file.path

            try:
                with open(file_path, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if not line:
                            continue

                        parts = line.split(' ', 3) # Split into timestamp_date, timestamp_time, level, message
                        if len(parts) < 4:
                            continue # Skip malformed lines

                        timestamp_str = f"{parts[0]} {parts[1]}"
                        level = parts[2]
                        message = parts[3]

                        # c. Maintain a dictionary counts = { level: int } and increment counts per log level
                        log_counts[level] = log_counts.get(level, 0) + 1

                        # d. Build a set of unique error types extracted from message prefix
                        if level == 'ERROR':
                            error_match = re.match(r'^([A-Za-z0-9]+):\s*', message)
                            if error_match:
                                unique_errors.add(error_match.group(1))

                        # f. Bonus: store timestamps in an array(T) as Unix epoch ints and compute the earliest and latest log time.
                        try:
                            dt_object = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                            epoch_time = int(dt_object.timestamp())
                            timestamps.append(epoch_time)

                            if earliest_time is None or dt_object < earliest_time:
                                earliest_time = dt_object
                            if latest_time is None or dt_object > latest_time:
                                latest_time = dt_object
                        except ValueError:
                            # Handle cases where timestamp parsing fails
                            pass

            except IOError:
                return render(request, 'log_analyzer/analysis_results.html', {'error_message': 'Could not read the log file.'})

            context = {
                'log_counts': sorted(log_counts.items()),
                'unique_errors': sorted(list(unique_errors)),
                'earliest_time': earliest_time,
                'latest_time': latest_time,
            }
            return render(request, 'log_analyzer/analysis_results.html', context)
    else:
        form = LogFileUploadForm()
    return render(request, 'log_analyzer/upload_log.html', {'form': form})