
from django.shortcuts import render
from sales.models import Sale
from inventory.models import Drink
from django.db.models import Sum


def daily_report(request):
    sales = Sale.objects.all()

    total_revenue = sales.aggregate(
        total=Sum('total_price')
    )['total'] or 0

    context = {
        "sales": sales,
        "total_revenue": total_revenue
    }

    return render(request, "reports/daily_report.html", context)


def dashboard(request):
    sales = Sale.objects.all()

    total_revenue = sales.aggregate(Sum('total_price'))['total_price__sum'] or 0
    total_sales = sales.count()
    total_drinks = Drink.objects.count()

    low_stock = Drink.objects.filter(stock_quantity__lte=10)

    context = {
        "total_revenue": total_revenue,
        "total_sales": total_sales,
        "total_drinks": total_drinks,
        "low_stock": low_stock,
        "sales": sales.order_by('-date')[:10],
    }

    return render(request, "reports/dashboard.html", context)