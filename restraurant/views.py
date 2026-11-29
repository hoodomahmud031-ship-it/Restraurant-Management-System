
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Category, MenuItem, Customer, Order
from .forms import CustomerForm
from decimal import Decimal


# HOME
def home(request):
    return render(request, 'restraurant/home.html')


# MENU
def menu(request):
    items = MenuItem.objects.filter(available=True)
    categories = Category.objects.all()

    return render(request, 'restraurant/menu.html', {
        'items': items,
        'categories': categories
    })


# CUSTOMER LIST + SEARCH
def customers(request):
    search = request.GET.get('search', '')

    customers_list = Customer.objects.all()

    if search:
        customers_list = customers_list.filter(
            Q(name__icontains=search) |
            Q(phone__icontains=search) |
            Q(email__icontains=search)
        )

    return render(request, 'restraurant/customers.html', {
        'customers': customers_list,
        'search': search
    })


# ADD CUSTOMER
def customer_add(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Customer added successfully!')
            return redirect('customers')
    else:
        form = CustomerForm()

    return render(request, 'restraurant/customer_form.html', {
        'form': form,
        'title': 'Add Customer'
    })


# EDIT CUSTOMER
def customer_edit(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            messages.success(request, 'Customer updated successfully!')
            return redirect('customers')
    else:
        form = CustomerForm(instance=customer)

    return render(request, 'restraurant/customer_form.html', {
        'form': form,
        'title': 'Edit Customer'
    })


# DELETE CUSTOMER
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully!')
        return redirect('customers')

    return render(request, 'restraurant/customer_confirm_delete.html', {
        'customer': customer
    })


# VIEW CUSTOMER DETAILS
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    return render(request, 'restraurant/customer_detail.html', {
        'customer': customer
    })


# ORDERS
def orders(request):
    orders_list = Order.objects.select_related(
        'customer'
    ).all()

    return render(request, 'restraurant/orders.html', {
        'orders': orders_list
    })


# DASHBOARD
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


# SERVICES
def services(request):
    return render(request, 'restraurant/services.html')
