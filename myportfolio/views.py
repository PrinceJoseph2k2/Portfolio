from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Skill, Project, Education, SocialLink, ContactMessage

def home(request):
    context = {
        'name': 'Prince Joseph Gaga-a',
        'title': 'Graphics Designer',
        'tagline': 'I love the Youth',
    }
    return render(request, 'myportfolio/home.html', context)

def about(request):
    context = {
        'name': 'Prince Joseph Gaga-a',
        'background': 'I am a sporty and driven individual who once excelled as an honor student before shifting my focus toward athletics. My passion for sports led me to represent my city for several years, where I developed discipline, resilience, and a strong competitive mindset.',
        'goals': 'Currently, I am in college, doing my best to succeed and working hard to achieve my goal of graduating. I remain hopeful for a better future and believe that all the effort and sacrifices I am making now will soon pay off.',
        'interests': 'Today, I continue my journey as a trainer and coach, helping others grow and improve while sharing the knowledge and experience I’ve gained over the years. Outside of coaching, I enjoy playing computer games, fishing on weekends, and going on long-distance bike rides to stay active and clear my mind.',
    }
    return render(request, 'myportfolio/about.html', context)

def skills(request):
    skills = Skill.objects.all()
    # Group skills by category
    skills_by_category = {}
    for skill in skills:
        if skill.category not in skills_by_category:
            skills_by_category[skill.category] = []
        skills_by_category[skill.category].append(skill)
    
    context = {
        'skills_by_category': skills_by_category,
    }
    return render(request, 'myportfolio/skills.html', context)

def projects(request):
    projects = Project.objects.all()
    context = {
        'projects': projects,
    }
    return render(request, 'myportfolio/projects.html', context)

def education(request):
    education_list = Education.objects.all()
    context = {
        'education_list': education_list,
    }
    return render(request, 'myportfolio/education.html', context)

def contact(request):
    social_links = SocialLink.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            messages.success(request, 'Thank you for your message! I will get back to you soon.')
            return redirect('contact')
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    context = {
        'social_links': social_links,
        'email': 'princejosephgagaa19@gmail.com',  # Update with real email
    }
    return render(request, 'myportfolio/contact.html', context)