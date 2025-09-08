from django.shortcuts import render
from .models import Student
from edge.utils import parse_csv_line


def student_list(request):
    """Display all students with their grades."""
    students = Student.objects.all()
    context = {
        'students': students,
        'title': 'Student Grade Analyzer'
    }
    return render(request, 'student_analyzer/list.html', context)


def add_student(request):
    """Add or update student from CSV input."""
    if request.method == 'POST':
        csv_input = request.POST.get('csv_input', '').strip()
        
        try:
            parts = parse_csv_line(csv_input)  # Using shared utility
            if len(parts) < 3:
                raise ValueError("CSV must have at least ID, name, and one score")
            
            student_id = parts[0]
            name = parts[1]
            scores = [float(s) for s in parts[2:]]
            
            student, created = Student.objects.update_or_create(
                student_id=student_id,
                defaults={'name': name, 'scores': scores}
            )
            
            action = "created" if created else "updated"
            message = f"Student {name} ({student_id}) {action} successfully."
            
        except Exception as e:
            message = f"Error processing student data: {str(e)}"
        
        context = {
            'message': message,
            'title': 'Add Student Result'
        }
        return render(request, 'student_analyzer/add_result.html', context)
    
    context = {'title': 'Add Student'}
    return render(request, 'student_analyzer/add_form.html', context)
