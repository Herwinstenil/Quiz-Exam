from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import BackgroundImage
from .models import Question, Answer, ScoreSummary
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

# Show background on homepage
def index(request):
    bg_image = BackgroundImage.objects.last()
    return render(request, "exam.html", {'bg_image': bg_image})

# Quiz submission success page
def submitted(request):
    return render(request, "submittedquiz.html")

def onetime(request):
    return render(request, "already_submitted.html")

# Signup page
def SigninPage(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('password1')
        pass2 = request.POST.get('password2')

        if pass1 != pass2:
            return render(request, 'signin.html', {'error': 'Passwords do not match.'})
        if not uname or not email or not pass1:
            return render(request, 'signin.html', {'error': 'All fields are required.'})

        try:
            my_user = User.objects.create_user(username=uname, email=email, password=pass1)
            my_user.save()
            return redirect('login')
        except Exception as e:
            return render(request, 'signin.html', {'error': str(e)})

    return render(request, 'signin.html')

# Login Page
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("pass")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("exam")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")
    return render(request, "login.html")

# Quiz Pages
@login_required(login_url='login')
def quiz1_view(request):
    questions = Question.objects.all().order_by('id')[:5]
    already_answered = Answer.objects.filter(
        participant=request.user,
        question__in=questions
    ).count()

    # If all 5 questions are already answered, don't allow to retake the exam
    if already_answered == len(questions):
        return render(request, 'already_submitted.html')  

    if request.method == 'POST':
        for question in questions:
            selected_option = request.POST.get(f'q{question.id}')
            Answer.objects.update_or_create(
                participant=request.user,
                question=question,
                defaults={
                    'selected_option': selected_option if selected_option else '',
                    'is_correct': selected_option == question.correct_option if selected_option else False
                }
            )
        update_user_score(request.user) 
        return redirect('quiz2')

    return render(request, 'quiz1.html', {'questions': questions})

@login_required(login_url='login')
def quiz2_view(request):
    questions = Question.objects.all().order_by('id')[5:10]
    already_answered = Answer.objects.filter(
        participant=request.user,
        question__in=questions
    ).count()

    # If all 5 questions are already answered, don't allow to retake the exam
    if already_answered == len(questions):
        return render(request, 'already_submitted.html')  

    if request.method == 'POST':
        for question in questions:
            selected_option = request.POST.get(f'q{question.id}')
            Answer.objects.update_or_create(
                participant=request.user,
                question=question,
                defaults={
                    'selected_option': selected_option if selected_option else '',
                    'is_correct': selected_option == question.correct_option if selected_option else False
                }
            )
        update_user_score(request.user) 
        return redirect('quiz3')

    return render(request, 'quiz2.html', {'questions': questions})

@login_required(login_url='login')
def quiz3_view(request):
    questions = Question.objects.all().order_by('id')[10:15]
    already_answered = Answer.objects.filter(
        participant=request.user,
        question__in=questions
    ).count()

    # If all 5 questions are already answered, don't allow to retake the exam
    if already_answered == len(questions):
        return render(request, 'already_submitted.html')  

    if request.method == 'POST':
        for question in questions:
            selected_option = request.POST.get(f'q{question.id}')
            Answer.objects.update_or_create(
                participant=request.user,
                question=question,
                defaults={
                    'selected_option': selected_option if selected_option else '',
                    'is_correct': selected_option == question.correct_option if selected_option else False
                }
            )
        update_user_score(request.user) 
        return redirect('quiz4')

    return render(request, 'quiz3.html', {'questions': questions})

@login_required(login_url='login')
def quiz4_view(request):
    questions = Question.objects.all().order_by('id')[15:20]
    already_answered = Answer.objects.filter(
        participant=request.user,
        question__in=questions
    ).count()

    # If all 5 questions are already answered, don't allow to retake the exam
    if already_answered == len(questions):
        return render(request, 'already_submitted.html')  

    if request.method == 'POST':
        for question in questions:
            selected_option = request.POST.get(f'q{question.id}')
            Answer.objects.update_or_create(
                participant=request.user,
                question=question,
                defaults={
                    'selected_option': selected_option if selected_option else '',
                    'is_correct': selected_option == question.correct_option if selected_option else False
                }
            )
        update_user_score(request.user) 
        return redirect('quiz5')

    return render(request, 'quiz4.html', {'questions': questions})

@login_required(login_url='login')
def quiz5_view(request):
    questions = Question.objects.all().order_by('id')[20:25]
    already_answered = Answer.objects.filter(
        participant=request.user,
        question__in=questions
    ).count()
     # If all 5 questions are already answered, don't allow to retake the exam
    if already_answered == len(questions):
        return redirect('already_submitted')

    if request.method == 'POST':
        for question in questions:
            selected_option = request.POST.get(f'q{question.id}')
            Answer.objects.update_or_create(
                participant=request.user,
                question=question,
                defaults={
                    'selected_option': selected_option if selected_option else '',
                    'is_correct': selected_option == question.correct_option if selected_option else False
                }
            )
        update_user_score(request.user) 
        return redirect('submittedquiz')

    return render(request, 'quiz5.html', {'questions': questions})

@csrf_exempt
@login_required
def save_all_answers(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user = request.user
        for item in data.get('answers', []):
            question_id = item.get('question_id')
            selected_option = item.get('selected_option', '')

            try:
                question = Question.objects.get(id=question_id)
            except Question.DoesNotExist:
                continue

            is_correct = (selected_option == question.correct_option) if selected_option else False

            Answer.objects.update_or_create(
                participant=user,
                question=question,
                defaults={
                    'selected_option': selected_option if selected_option else '',
                    'is_correct': is_correct
                }
            )
        update_user_score(request.user)  
        return JsonResponse({'status': 'success'})
    return JsonResponse({'error': 'Invalid request'}, status=400)

@csrf_exempt
@login_required(login_url='login')
def save_single_answer(request):
    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        selected_option = request.POST.get('selected_option', '')

        if question_id:
            try:
                question = Question.objects.get(id=question_id)
                Answer.objects.update_or_create(
                    participant=request.user,
                    question=question,
                    defaults={
                        'selected_option': selected_option,
                        'is_correct': selected_option == question.correct_option
                    }
                )
                update_user_score(request.user)  
                return JsonResponse({'status': 'saved'})
            except Question.DoesNotExist:
                return JsonResponse({'error': 'Question not found'}, status=404)

    return JsonResponse({'error': 'Invalid request'}, status=400)

def update_user_score(user):
    total = Question.objects.count()
    answered = Answer.objects.filter(participant=user).exclude(selected_option__in=['', None]).count()
    correct = Answer.objects.filter(participant=user, is_correct=True).exclude(selected_option__in=['', None]).count()

    print(f"DEBUG: user={user.username}, total={total}, answered={answered}, correct={correct}")

    summary, created = ScoreSummary.objects.update_or_create(
        participant=user,
        defaults={
            'total_questions': total,
            'answered_questions': answered,
            'score': correct,
        }
    )
    print(f"DEBUG: ScoreSummary saved: {summary}")


