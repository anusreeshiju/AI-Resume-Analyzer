from django.shortcuts import render
from .models import Resume
from .utils import extract_resume_data
from .ats import calculate_ats_score
from .roles import JOB_ROLES


def home(request):
    return render(request, 'home.html')


def upload(request):
    if request.method == "POST":
        file = request.FILES['resume']

        resume = Resume.objects.create(resume=file)

        data = extract_resume_data(resume.resume.path)

        role = request.POST.get("role")

        required_skills = JOB_ROLES.get(role, [])

        missing_skills = []

        for skill in required_skills:
            if skill.lower() not in [s.lower() for s in data["skills"]]:
                missing_skills.append(skill)

        data["role"] = role
        data["missing_skills"] = missing_skills

        score, suggestions = calculate_ats_score(data)

        data["score"] = score
        data["suggestions"] = suggestions

        return render(request, "result.html", data)

    return render(request, "upload.html")