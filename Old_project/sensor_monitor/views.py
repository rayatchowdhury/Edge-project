from django.shortcuts import render
from django.http import HttpResponse
import array
import random
import json

# Sensor monitoring functions from problem7.py
def rolling_average(int_array, window_size):
    """
    Calculates the rolling average over an array of integers.
    """
    if window_size > len(int_array):
        return []
    averages = []
    # Using a sliding window approach
    current_sum = sum(int_array[0:window_size])
    averages.append(current_sum / window_size)

    for i in range(len(int_array) - window_size):
        current_sum += int_array[i + window_size] - int_array[i]
        averages.append(current_sum / window_size)

    return averages

def detect_anomalies(avg_list, threshold):
    """
    Finds indices where the average value exceeds a threshold.
    """
    return [i for i, avg in enumerate(avg_list) if avg > threshold]

def process_sensor_data(sensor_data, window_size=3, threshold=70.0):
    """
    Process sensor data and detect anomalies
    """
    results = {}
    
    for name, readings in sensor_data.items():
        # Convert to array if needed
        if isinstance(readings, list):
            sensor_array = array.array('i', readings)
        else:
            sensor_array = readings
            
        # Calculate rolling averages
        averages = rolling_average(sensor_array, window_size)
        
        # Detect anomalies
        anomalies = detect_anomalies(averages, threshold)
        
        results[name] = {
            'readings': list(sensor_array),
            'averages': [round(avg, 2) for avg in averages],
            'anomalies': anomalies,
            'anomaly_count': len(anomalies)
        }
    
    return results

def home(request):
    """
    Display the homepage with a link to the Sensor Data Aggregator app.
    """
    return render(request, 'sensor_monitor/home.html')

def index(request):
    """
    Display the sensor monitoring form
    """
    return render(request, 'sensor_monitor/index.html')

def analyze_sensors(request):
    """
    Process sensor data and return results
    """
    if request.method == 'POST':
        try:
            # Get parameters from form
            window_size = int(request.POST.get('window_size', 3))
            threshold = float(request.POST.get('threshold', 70.0))
            
            # Get sensor data
            sensor_data = {}
            
            # Parse sensor data from form
            for key in request.POST:
                if key.startswith('sensor_') and key.endswith('_data'):
                    sensor_name = key.replace('sensor_', '').replace('_data', '').title()
                    readings_str = request.POST.get(key, '')
                    if readings_str.strip():
                        try:
                            readings = [int(x.strip()) for x in readings_str.split(',') if x.strip()]
                            if readings:
                                sensor_data[f'Sensor-{sensor_name}'] = readings
                        except ValueError:
                            pass
            
            # If no manual data provided, use default sample data
            if not sensor_data:
                sensor_data = {
                    'Sensor-Alpha': [65, 68, 66, 70, 72, 69, 75, 80, 78, 82, 79],
                    'Sensor-Beta': [60, 62, 61, 64, 63, 65, 67, 69, 66, 68, 70],
                    'Sensor-Gamma': [72, 75, 80, 85, 82, 78, 88, 92, 87, 90, 85]
                }
            
            # Process the data
            results = process_sensor_data(sensor_data, window_size, threshold)
            
            # Generate additional random readings if requested
            simulate_new = request.POST.get('simulate_new', False)
            if simulate_new:
                # Add 5 new random readings to each sensor
                for sensor_name in sensor_data:
                    for _ in range(5):
                        new_reading = random.randint(60, 90)
                        sensor_data[sensor_name].append(new_reading)
                
                # Reprocess with new data
                results = process_sensor_data(sensor_data, window_size, threshold)
            
            context = {
                'results': results,
                'window_size': window_size,
                'threshold': threshold,
                'simulated': simulate_new
            }
            
            return render(request, 'sensor_monitor/results.html', context)
            
        except Exception as e:
            return HttpResponse(f"Error processing data: {str(e)}", status=400)
    
    return render(request, 'sensor_monitor/index.html')

def api_analyze(request):
    """
    API endpoint for sensor analysis (JSON response)
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            sensor_data = data.get('sensor_data', {})
            window_size = data.get('window_size', 3)
            threshold = data.get('threshold', 70.0)
            
            if not sensor_data:
                return HttpResponse(
                    json.dumps({'error': 'No sensor data provided'}),
                    content_type='application/json',
                    status=400
                )
            
            results = process_sensor_data(sensor_data, window_size, threshold)
            
            return HttpResponse(
                json.dumps({
                    'status': 'success',
                    'results': results,
                    'parameters': {
                        'window_size': window_size,
                        'threshold': threshold
                    }
                }),
                content_type='application/json'
            )
            
        except Exception as e:
            return HttpResponse(
                json.dumps({'error': str(e)}),
                content_type='application/json',
                status=500
            )
    
    return HttpResponse(
        json.dumps({'error': 'Only POST method allowed'}),
        content_type='application/json',
        status=405
    )