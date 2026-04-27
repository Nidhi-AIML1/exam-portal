from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ExamFormForm

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def fill_form(request):
    if request.method == 'POST':
        form = ExamFormForm(request.POST)
        if form.is_valid():
            exam = form.save(commit=False)
            exam.user = request.user
            exam.save()
            return render(request, 'success.html')
    else:
        form = ExamFormForm()
    
    return render(request, 'form.html', {'form': form})