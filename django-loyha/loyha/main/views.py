from django.shortcuts import render, redirect, get_object_or_404
from .models import Question, Choice
# Create your views here.
from django.db.models import F


def home(request):
    questions = Question.objects.all()
    return render(request, 'home.html', {
        'questions':questions
    })
    
    
def control(request):
    questions = Question.objects.all()
    return render(request, 'administration.html', {
        'questions':questions
    })


def details_control(request, id):
    question = get_object_or_404(Question, id=id)
    bug = None

    if request.method == 'POST':
        choice_id = request.POST.get('choice')
        if choice_id:
            choice = get_object_or_404(Choice, id=choice_id, question=question)
            choice.scores = F('scores') + 1
            choice.save()
            return redirect('control')
        else:
            bug = 'Biror variantni tanlang'

    return render(request, 'admin_detaiIs.html', {
        'question': question,
        'bug': bug,
    })

def details(request, id):
    question = get_object_or_404(Question, id=id)
    bug = None

    if request.method == 'POST':
        choice_id = request.POST.get('choice')
        if choice_id:
            choice = get_object_or_404(Choice, id=choice_id, question=question)
            choice.scores = F('scores') + 1
            choice.save()
            return redirect('home')
        else:
            bug = 'Biror variantni tanlang'

    return render(request, 'details.html', {
        'question': question,
        'bug': bug,
    })



def results(request, id):
    question = get_object_or_404(Question, id=id)
    choices = question.choices.order_by('-scores')
    return render(request, 'results.html', {
        'question': question,
        'choices': choices,
    })


def results_admin(request, id):
    question = get_object_or_404(Question, id=id)
    choices = question.choices.order_by('-scores')
    return render(request, 'result_admin.html', {
        'question': question,
        'choices': choices,
    })




def create_question(request):
    if request.method == 'POST':
        question_text = request.POST.get('question')
        choices = request.POST.getlist('choices')
        if question_text and choices:
            question = Question.objects.create(question=question_text)
            for choice_text in choices:
                Choice.objects.create(question=question, choice_text=choice_text)
            return redirect('home')
    return render(request, 'create_question.html')




def create_question_admin(request):
    if request.method == 'POST':
        question_text = request.POST.get('question')
        choices = request.POST.getlist('choices')
        if question_text and choices:
            question = Question.objects.create(question=question_text)
            for choice_text in choices:
                Choice.objects.create(question=question, choice_text=choice_text)
            return redirect('control')
    return render(request, 'crquest_admin.html')



def update_question(request, id):
    question = get_object_or_404(Question, id=id)
    if request.method == 'POST':
        question_name = request.POST.get('question')
        choices = request.POST.getlist('choices')
        if question_name and choices:
            question.question = question_name
            question.save()
            question.choices.all().delete()
            for choice_name in choices:
                Choice.objects.create(question=question, choice_text=choice_name)
            return redirect('home')
    return render(request, 'update_question.html', {
        'question': question,
    })





def delete(request, id):
    question = get_object_or_404(Question, id=id)
    if request.method == 'POST':
        question.delete()
    return redirect('control')





def login(request):
    error = None
    if request.method == 'POST':
        login = request.POST["login"]
        password = request.POST["password"]
        if login == "admin" and password == "adm1n":
            return redirect('control')
        else:
            error = "Incorrect login or password"
    return render(request, 'signin.html', {
        'error': error
    })