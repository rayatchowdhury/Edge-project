from django.shortcuts import render
from .models import Event


def event_list(request):
    """Display all scheduled events."""
    events = Event.objects.all().order_by('start_time')
    context = {
        'events': events,
        'title': 'Event Scheduler'
    }
    return render(request, 'event_scheduler/list.html', context)
