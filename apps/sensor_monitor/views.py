from django.shortcuts import render

def sensor_dashboard(request):
    """Sensor monitoring dashboard."""
    context = {'title': 'Sensor Monitor'}
    return render(request, 'sensor_monitor/dashboard.html', context)
