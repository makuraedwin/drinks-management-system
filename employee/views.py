from django.shortcuts import render
from inventory.models import Drink
from sales.models import Sale
from django.shortcuts import render, redirect
from sales.models import Sale
from inventory.models import Drink
from inventory.models import StockOut

def dashboard(request):
    drinks = Drink.objects.all()
    recent_sales = Sale.objects.order_by('-date')[:5]

    return render(request, "employee/dashboard.html", {
        "drinks": drinks,
        "recent_sales": recent_sales
    })



def add_sale(request):
    drinks = Drink.objects.all()

    if request.method == "POST":
        drink_id = request.POST['drink']
        quantity = int(request.POST['quantity'])

        drink = Drink.objects.get(id=drink_id)

        sale = Sale.objects.create(
            drink=drink,
            quantity=quantity,
            recorded_by=request.user
        )

        return redirect('employee_dashboard')

    return render(request, "employee/add_sale.html", {"drinks": drinks})



def add_usage(request):
    drinks = Drink.objects.all()

    if request.method == "POST":
        drink_id = request.POST['drink']
        quantity = int(request.POST['quantity'])
        reason = request.POST['reason']

        drink = Drink.objects.get(id=drink_id)

        StockOut.objects.create(
            drink=drink,
            quantity=quantity,
            reason=reason,
            recorded_by=request.user.username
        )

        return redirect('employee_dashboard')

    return render(request, "employee/add_usage.html", {"drinks": drinks})



def history(request):
    sales = Sale.objects.filter(recorded_by=request.user).order_by('-date')

    return render(request, "employee/history.html", {
        "sales": sales
    })