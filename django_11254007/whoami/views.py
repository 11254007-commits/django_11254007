from django.shortcuts import render

def whoami_view(request):
    context = {
        'student_id': '11254007',
        'student_name': '張宇涵'
    }
    return render(request, 'whoami/whoami.html', context)
