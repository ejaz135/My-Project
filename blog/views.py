from django.http import HttpResponse
from django.shortcuts import render , redirect
from django.http import Http404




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


STUDENT_LIST = [
    {"name": "Ejaz Hussain", "reg_no": "2024-KIU-BS5099", "course": "BSSE", "semester": "6th", "age": 21, "gender": "Male", "city": "Skardu", "university": "KIU", "email": "ejaz@example.com", "hobbies": "Cricket, Drawing, Programming", "bio": "Learning web development.", "photo": "images/IMG_3529.jpg"},
    {"name": "Muhaddisa", "reg_no": "2024-KIU-BS0001", "course": "BSIT", "semester": "6th", "age": 19, "gender": "Female", "city": "Gilgit", "university": "KIU", "email": "muhaddisa@example.com", "hobbies": "Reading, Painting", "bio": "Interested in databases.","photo": "images/muhaddisa.jpg"},
    {"name": "Sakina", "reg_no": "2023-KIU-BS4117", "course": "BSIT", "semester": "8th", "age": 19, "gender": "Female", "city": "Gilgit", "university": "KIU", "email": "sakina@example.com", "hobbies": "Football, Hiking", "bio": "Enjoys Python.","photo": "images/sakina.jpg"},
    {"name": "Eraj Fatima", "reg_no": "2025-KIU-BS4221", "course": "BSSE", "semester": "4th", "age": 20, "gender": "Female", "city": "Gilgit", "university": "KIU", "email": "eraj@example.com", "hobbies": "Writing, Design", "bio": "Likes UI design.","photo": "images/eraj.jpg"},
    {"name": "Komal", "reg_no": "2024-KIU-BS0004", "course": "BSAI", "semester": "4th", "age": 20, "gender": "Female", "city": "Gilgit", "university": "KIU", "email": "komal@example.com", "hobbies": "Gaming, Cricket", "bio": "New to programming.", "photo": "images/komal.jpg"},
]

def students(request):
    return render(request, "students.html", {"students": STUDENT_LIST})

def student_detail(request, reg_no):
    for student in STUDENT_LIST:
        if student["reg_no"] == reg_no:
            return render(request, "student_detail.html", {"student": student})
    raise Http404("Student not found")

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