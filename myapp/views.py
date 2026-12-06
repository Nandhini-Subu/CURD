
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
