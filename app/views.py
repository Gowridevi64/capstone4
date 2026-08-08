from django.shortcuts import render
from app.models import profile
from django.template import loader
from django.http import HttpResponse
import pdfkit


def accept(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("mobile")
        about = request.POST.get("about")
        degree = request.POST.get("degree")
        university = request.POST.get("university")
        school = request.POST.get("school")
        previous_work = request.POST.get("previous_work")
        skills = request.POST.get("skills")

        profile1 = profile(
            name=name,
            email=email,
            phone=phone,
            summary=about,
            degree=degree,
            university=university,
            school=school,
            previous_work=previous_work,
            skills=skills
        )

        profile1.save()

    return render(request, "app/accept.html")


def resume(request, id):
    user_profile = profile.objects.get(id=id)

    template = loader.get_template("app/resume.html")
    html = template.render({"user_profile": user_profile})

    config = pdfkit.configuration(
        wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
    )

    options = {
        "page-size": "A4",
        "encoding": "UTF-8",
        "enable-local-file-access": ""
    }

    pdf = pdfkit.from_string(
        html,
        False,
        configuration=config,
        options=options
    )

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="resume.pdf"'

    return response