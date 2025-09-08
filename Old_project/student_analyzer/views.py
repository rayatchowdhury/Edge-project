from django.shortcuts import render, redirect
from .models import Student

def student_list(request):
    students = Student.objects.all()
    report = []
    for student in students:
        report.append({
            "id": student.student_id,
            "name": student.name,
            "average": student.compute_average(),
            "grade": student.get_grade()
        })
    
    # Sort by descending average
    report_sorted = sorted(report, key=lambda x: x['average'], reverse=True)
    
    return render(request, 'student_analyzer/student_list.html', {'report': report_sorted})

def add_student(request):
    if request.method == 'POST':
        csv_input = request.POST.get('csv_input')
        try:
            parts = [p.strip() for p in csv_input.split(',')]
            student_id = parts[0]
            name = parts[1]
            scores = [float(s) for s in parts[2:]]
            
            student, created = Student.objects.update_or_create(
                student_id=student_id,
                defaults={'name': name, 'scores': scores}
            )
            message = f"Student {name} ({student_id}) added/updated successfully."
        except Exception as e:
            message = f"Error adding student: {e}"
        return render(request, 'student_analyzer/add_student_result.html', {'message': message})
    return render(request, 'student_analyzer/add_student_form.html')