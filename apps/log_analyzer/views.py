from django.shortcuts import render

def log_upload(request):
    """Log file upload and analysis."""
    context = {'title': 'Log File Analyzer'}
    return render(request, 'log_analyzer/upload.html', context)
