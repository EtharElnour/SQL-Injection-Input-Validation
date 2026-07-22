import re
from .models import Part
from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt


def login_page(request):
    return HttpResponse(
        '''
        <form method="POST" action="/login/">
            <input name="username" placeholder="username"><br>
            <input name="password" type="password" placeholder="password"><br>
            <button type="submit">Log In</button>
        </form>
        '''
    )


@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return HttpResponse("Please use the login form.")

    username = request.POST.get("username", "")
    password = request.POST.get("password", "")

    query = (
        "SELECT * FROM accounts_technician "
        f"WHERE username = '{username}' "
        f"AND password = '{password}'"
    )

    with connection.cursor() as cursor:
        cursor.execute(query)
        technician = cursor.fetchone()

    if technician:
        return HttpResponse("Login successful")

    return HttpResponse("Invalid username or password")


def parts_search_page(request):
    return HttpResponse(
        """
        <h1>OAS Bay Parts Search</h1>

        <form method="GET" action="/api/parts/">
            <label for="part-name">Part name:</label>
            <input
                id="part-name"
                name="name"
                type="text"
                placeholder="Example: oil"
                required
                maxlength="50"
                pattern="[A-Za-z0-9 ]+"
                title="Use only letters, numbers, and spaces."
>
            <button type="submit">Search</button>
        </form>
        """
    )



def search_parts(request):
    term = request.GET.get("name", "").strip()

    if not term:
        return JsonResponse(
            {"error": "A part name is required."},
            status=400,
        )

    if len(term) > 50:
        return JsonResponse(
            {"error": "The part name must not exceed 50 characters."},
            status=400,
        )

    if not re.fullmatch(r"[A-Za-z0-9 ]+", term):
        return JsonResponse(
            {
                "error": (
                    "Only letters, numbers, and spaces are allowed."
                )
            },
            status=400,
        )

    parts = Part.objects.filter(name__icontains=term).values(
        "id",
        "name",
        "price",
    )

    return JsonResponse(list(parts), safe=False)
