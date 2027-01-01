from django.http import HttpResponse
from django.shortcuts import render , redirect




def profiles(request):
    return HttpResponse("My name is Ejaz hussain.I am a BSSE student in KIU.And i am learning Web Development at Ai bootcamp")

def hobbies(request):
    return HttpResponse("My hobbies are : playing cricket,making drawings and do programming")

def education(request):
    return HttpResponse("I done my matric from GBHST and FSC from GBHSSG.")

def goals(request):
    return HttpResponse("My goal is to be A Software Engineer")

# this is dynamic url
def profile(request, Std_name):
    return HttpResponse(f"<h1>My name is {Std_name}.I am a BSSE student in KIU.And i am learning Web Development at Ai bootcamp</h1>")

def my_intro(request):
    return HttpResponse("My Introduction<br>Name: Ejaz Hussain<br>Age :21<br>City : Gilgit<br> Qualification: Undergraduate <br> Favorite Language : Python")

def my_page(request):
    return render(request, "index.html")

def info(request):
    data = {
        "name": "Ejaz Hussain",
        "semester": "6th",
        "university": "KIU"
    }
    return render(request, "info.html", data)


# Students ka common data (dono pages use karenge)
STUDENTS = [
    {"name": "Ejaz Hussain", "std_id": "BSSE-12345", "class": "BSSE", "section": "A", "roll_no": "12", "academic_year": "2023-2024", "gender": "Male", "religion": "Islam", "blood_group": "O+"},
    {"name": "Nadia", "std_id": "BSCS-12345", "class": "BSCS", "section": "A", "roll_no": "12", "academic_year": "2023-2024", "gender": "female", "religion": "Islam", "blood_group": "O+"},
]

SUBJECTS = ["Web Engineering", "Database Systems", "Operating Systems",
            "Software Design", "Computer Networks"]


def make_result(name, marks):
    total = sum(marks)
    total_max = len(marks) * 100      # har subject 100 ka
    percentage = round(total / total_max * 100, 2)

    return {
        "name": name,
        "subjects": [{"title": t, "marks": m} for t, m in zip(SUBJECTS, marks)],
        "total": total,
        "total_max": total_max,
        "percentage": percentage,
    }


RESULTS = [
    make_result("Ejaz Hussain", [92, 85, 74, 66, 55]),
    make_result("Nadia", [88, 95, 79, 82, 45]),
]


def std_data(request):
    std = {
        "name": "Ejaz Hussain",
        "std_id": "BSSE-12345",
        "class": "BSSE",
        "section": "A",
        "roll_no": "12",
        "academic_year": "2023-2024",
        "gender": "Male",
        "religion": "Islam",
        "blood_group": "O+",
        "Hobby": ["Playing Cricket", "Drawing", "Programming"],
        "std_info": STUDENTS,
        "results": RESULTS,
    }
    return render(request, "info.html", std)


def std2_data(request):
    std2 = {
        "name": "Nadia",
        "std_id": "BSCS-12345",
        "class": "BSCS",
        "section": "A",
        "roll_no": "12",
        "academic_year": "2023-2024",
        "gender": "female",
        "religion": "Islam",
        "blood_group": "O+",
        "Hobby": ["Playing Cricket", "Drawing", "Programming"],
        "std_info": STUDENTS,
        "results": RESULTS,
    }
    return render(request, "info.html", std2)
def contact(request):
    return HttpResponse("<h1>Contact Us</h1>")

def registration(request):
    return HttpResponse("<h1>Registration</h1>")
def home(request):
    return HttpResponse("Welcome to my Website")


from django.shortcuts import render, redirect

def contact(request):
    if request.method == "POST":
        request.session["contact_data"] = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "message": request.POST.get("message"),
        }
        return redirect("contactdetail")
    return render(request, "contact.html")

def contactdetail(request):
    data = request.session.get("contact_data")
    if not data:
        return redirect("contact")
    return render(request, "contactdetail.html", data)
def aboutus(request):
    return render(request, "aboutus.html")

def registration(request):
    context = {}

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        std_id = request.POST.get("std_id")
        program = request.POST.get("program")
        gender = request.POST.get("gender")

        context = {
            "success": True,
            "name": name,
            "email": email,
            "std_id": std_id,
            "program": program,
            "gender": gender,
        }

    return render(request, "registration.html", context)