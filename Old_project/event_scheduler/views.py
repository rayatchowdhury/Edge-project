from django.shortcuts import render, redirect
from .models import Event
from datetime import datetime, time

def event_list(request):
    events = Event.objects.all()
    return render(request, 'event_scheduler/event_list.html', {'events': events})

def add_event(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        start_time_str = request.POST.get('start_time')
        end_time_str = request.POST.get('end_time')

        try:
            start_time = datetime.strptime(start_time_str, '%H:%M').time()
            end_time = datetime.strptime(end_time_str, '%H:%M').time()

            new_event = Event(title=title, start_time=start_time, end_time=end_time)

            # Check for conflicts
            conflicting_events = []
            for existing_event in Event.objects.all():
                if new_event.conflicts_with(existing_event):
                    conflicting_events.append(existing_event)
            
            if conflicting_events:
                message = "Conflict detected with existing event(s): " + ", ".join([str(e) for e in conflicting_events])
                return render(request, 'event_scheduler/add_event_result.html', {'message': message, 'success': False})
            else:
                new_event.save()
                message = f"Event '{title}' added successfully."
                return render(request, 'event_scheduler/add_event_result.html', {'message': message, 'success': True})
        except ValueError:
            message = "Invalid time format. Please use HH:MM."
            return render(request, 'event_scheduler/add_event_result.html', {'message': message, 'success': False})
        except Exception as e:
            message = f"An error occurred: {e}"
            return render(request, 'event_scheduler/add_event_result.html', {'message': message, 'success': False})

    return render(request, 'event_scheduler/add_event_form.html')

def events_at_hour(request):
    hour_str = request.GET.get('hour')
    events_in_hour = []
    if hour_str:
        try:
            hour = int(hour_str)
            if 0 <= hour <= 23:
                # Create time objects for the start and end of the hour block
                start_of_hour = time(hour, 0)
                end_of_hour = time(hour, 59, 59) # 59 minutes, 59 seconds

                # Filter events that overlap with the given hour block
                # An event overlaps if its start is before the end of the hour AND its end is after the start of the hour
                events_in_hour = Event.objects.filter(
                    start_time__lt=end_of_hour,
                    end_time__gt=start_of_hour
                ).order_by('start_time')
            else:
                return render(request, 'event_scheduler/events_at_hour.html', {'error_message': "Hour must be between 0 and 23."})
        except ValueError:
            return render(request, 'event_scheduler/events_at_hour.html', {'error_message': "Invalid hour format."})

    return render(request, 'event_scheduler/events_at_hour.html', {'events': events_in_hour, 'hour': hour_str})