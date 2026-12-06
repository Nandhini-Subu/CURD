# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
```
math.html

<!DOCTYPE html>
<html>
<head>
    <title>FWAD Project</title>
</head>
<body>

    <h1 align="center">Churn Rate Calculator</h1>
    <h2 align="center">Nandhini S (26016907)</h2>

    <form method="post">
        {% csrf_token %}

        <label>Initial Customers Count:</label>
        <input type="number" name="InitCust" value="{{ ICC }}" required>
        <br><br>

        <label>Customers Lost Count:</label>
        <input type="number" name="CustLost" value="{{ CLC }}" required>
        <br><br>

        <input type="submit" value="Calculate">
        <br><br>

        <label><b>Churn Rate:</b></label>
        <input type="text" value="{{ churn_rate }}%" readonly>

    </form>

</body>
</html>

views.py


from django.shortcuts import render
def Churn_rate(request):
    return render(request, 'myapp/math.html')

def Churn_rate(request):
    ICC = 0
    CLC = 0
    churn_rate = 0

    if request.method == 'POST':
        ICC = float(request.POST.get('InitCust', 0))
        CLC = float(request.POST.get('CustLost', 0))

        if ICC > 0:
            churn_rate = (CLC / ICC) * 100

    return render(request, 'myapp/math.html', {
        'ICC': ICC,
        'CLC': CLC,
        'churn_rate': round(churn_rate, 2)
    })

urls.py

from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Churn_rate, name='Churn_rate'),
]
```


## OUTPUT
![alt text](<Screenshot 2026-12-06 184108.png>)

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


