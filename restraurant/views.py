from django.shortcuts import render
from .models import Category, MenuItem, Customer, Order
from decimal import Decimal


def home(request):
    return render(request, 'restraurant/home.html')


def menu(request):
    items = MenuItem.objects.filter(available=True)
    categories = Category.objects.all()

    return render(request, 'restraurant/menu.html', {
        'items': items,
        'categories': categories
    })


def customers(request):
    customers_list = Customer.objects.all()

    return render(request, 'restraurant/customers.html', {
        'customers': customers_list
    })


def orders(request):
    orders_list = Order.objects.select_related(
        'customer'
    ).all()

    return render(request, 'restraurant/orders.html', {
        'orders': orders_list
    })


def dashboard(request):
    total_customers = Customer.objects.count()
    total_orders = Order.objects.count()
    total_menu_items = MenuItem.objects.count()

    completed_orders = Order.objects.filter(status='Completed')

    total_revenue = sum(
        (order.total_price for order in completed_orders),
        Decimal('0.00')
    )

    recent_orders = Order.objects.select_related(
        'customer'
    ).order_by('-order_date')[:5]

    return render(request, 'restraurant/dashboard.html', {
        'total_customers': total_customers,
        'total_orders': total_orders,
        'total_menu_items': total_menu_items,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
    })


def services(request):
    return render(request, 'restraurant/services.html')