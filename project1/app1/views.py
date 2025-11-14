from django.shortcuts import render
def index_page(request):
    return render(request,"index.html")
def restaurent_desc(request):
    return render(request,"desc.html")
def restaurent(request):
    return render(request,"Master.html")
def MenuItem(request):
    return render(request,"menu.html")
def catogory(request):
    return render(request,"catogory.html")
def customer(request):
    return render(request,"customer.html")
def orders(request):
    return render(request,"orders.html")
def order_item(request):
    return render(request,"order_item.html")
def staff(request):
    return render(request,"staff.html")
# from django.shortcuts import render, redirect
# from django.contrib.auth import login, authenticate
# from .forms import UserRegisterForm
# from django.contrib import messages
# from django . http import HttpResponse
# def register(request):
#     if request.method == 'POST':
#         form = UserRegisterForm(request.POST)
#         if form.is_valid():
#             form.save()
#             username = form.cleaned_data.get('username')
#             messages.success(request, f'Account created for {username}!')
#     else:
#         form = UserRegisterForm()
#     return render(request, "register.html", {'form': form}) 
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegisterForm

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Account created for {username}!')
                return redirect('login')  
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index_page') 
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')
from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import MenuMaster
from .forms import MenuForm
def menu_entry(request):
    if request.method == 'POST':
        form = MenuForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Menu Item Added Successfully!")
            return redirect(menu_entry)
    else:
        form = MenuForm()
    return render(request, "menuentry.html", {'form': form})

def display_menu(request):
    menu = MenuMaster.objects.all()
    return render(request, "displaymenu.html", {'data': menu})
# delete the record
#menu
def delete1(request,pk):
    MenuMaster.objects.filter(id=pk).delete()
    return redirect(display_menu)

def delete_Menu(request):  
    allmenu=MenuMaster.objects.all().values()
    temp=loader.get_template('delete_menu.html')
    context={
        'data':allmenu,
        }
    return HttpResponse(temp.render(context,request))
#catogory master
from . models import CatogoryMaster
from . forms import CatogoryForm
def catogoryentry(request):
    context = {}
    context['form'] = CatogoryForm()
    return render(request, "catogoryentry.html", context)

def process_catogory(request):
    if request.method == 'POST':
        catogory_id_inp = request.POST.get('catogory_id')
        catogory_name_inp = request.POST.get('catogory_name')
        ob = CatogoryMaster(catogory_id=catogory_id_inp, catogory_name=catogory_name_inp)
        ob.save()
        messages.success(request, "Catogory Added Successfully!")
        return redirect(catogoryentry)
    else:
        return HttpResponse("Invalid Request Method.")
def display_catogory(request):
    menu =  CatogoryMaster.objects.all()
    return render(request, "displaycatogory.html", {'data': menu})
#catogory delete
def delete2(request,pk):
    CatogoryMaster.objects.filter(id=pk).delete()
    return redirect(display_catogory)

def delete_Catogory(request):  
    allmenu=CatogoryForm.objects.all().values()
    temp=loader.get_template('delete_catogory.html')
    context={
        'data':allmenu,
        }
    return HttpResponse(temp.render(context,request))

#customer master
from django.shortcuts import render, redirect
from .models import Customer, Order, OrderItem
from .forms import CustomerForm, OrderForm, OrderItemForm

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'customer_list.html', {'customers': customers})

def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer Added Successfully!")
            return redirect(add_customer)
    else:
        form = CustomerForm()
    return render(request, 'add_customer.html', {'form': form})
#customer delete
def delete3(request,pk):
    Customer.objects.filter(customer_id=pk).delete()
    return redirect(customer_list)

def delete_Customer(request):  
    allmenu=CustomerForm.objects.all().values()
    temp=loader.get_template('customer_list.html')
    context={
        'data':allmenu,
        }
    return HttpResponse(temp.render(context,request))
#Orders
def order_list(request):
    orders = Order.objects.select_related('customer').all()
    return render(request, 'order_list.html', {'orders': orders})

def add_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Order Added Successfully!")
            return redirect(add_order)
    else:
        form = OrderForm()
    return render(request, 'add_order.html', {'form': form})
#orders delete
def delete4(request,pk):
    Order.objects.filter(order_id=pk).delete()
    return redirect(order_list)

def delete_Order(request):  
    allmenu=OrderForm.objects.all().values()
    temp=loader.get_template('order_list.html')
    context={
        'data':allmenu,
        }
    return HttpResponse(temp.render(context,request))

#Order Items
def order_item_list(request):
    order_items = OrderItem.objects.select_related('order', 'item').all()
    return render(request, 'order_item_list.html', {'order_items': order_items})

def add_order_item(request):
    if request.method == 'POST':
        form = OrderItemForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "OrderItem Added Successfully!")
            return redirect(add_order_item)
    else:
        form = OrderItemForm()
    return render(request, 'add_order_item.html', {'form': form})
#ordersItem delete
def delete5(request,pk):
    OrderItem.objects.filter(order_item_id=pk).delete()
    return redirect(order_item_list)

def delete_orderItems(request):  
    allmenu=OrderItemForm.objects.all().values()
    temp=loader.get_template('order_item_list.html')
    context={
        'data':allmenu,
        }
    return HttpResponse(temp.render(context,request))
#staff
from .models import StaffMaster
from .forms import StaffForm
def staff_entry(request):
    if request.method == 'POST':
        form = StaffForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Staff Details Added Successfully!")
            return redirect(staff_entry)
    else:
        form = StaffForm()
    return render(request, "staffentry.html", {'form': form})

def display_staff(request):
    staff = StaffMaster.objects.all()
    return render(request, "displaystaff.html", {'data': staff})
#staff delete
def delete6(request,pk):
    StaffMaster.objects.filter(id=pk).delete()
    return redirect(display_staff)

def delete_staff(request):  
    allmenu=StaffForm.objects.all().values()
    temp=loader.get_template('displaystaff.html')
    context={
        'data':allmenu,
        }
    return HttpResponse(temp.render(context,request))

#search masters
#menu
from .forms import SearchForm
from .models import MenuMaster
from .forms import MenuForm
def search_menu(request):
    query = request.GET.get('q', '')
    if query:
        results = MenuMaster.objects.filter(item_name__icontains=query)
    else:
        results = MenuMaster.objects.all()

    context = {
        'items': results,
        'query': query,
    }
    return render(request, 'search_menu.html', context)
#catogory
from .models import CatogoryMaster
def search_catogory(request):
    query = request.GET.get('q', '')
    if query:
        results = CatogoryMaster.objects.filter(catogory_name__icontains=query)
    else:
        results = CatogoryMaster.objects.all()

    context = {
        'catogory': results,
        'query': query,
    }
    return render(request, 'search_catogory.html', context)
#customers
from . models import Customer
def search_customer(request):
    query = request.GET.get('q', '')
    if query:
        results = Customer.objects.filter(name__icontains=query)
    else:
        results = Customer.objects.all()

    context = {
        'customer': results,
        'query': query,
    }
    return render(request, 'search_customer.html', context)
#orders
from . models import Order
def search_orders(request):
    query = request.GET.get('q', '')
    if query:
        results = Order.objects.filter(delivery_type__icontains=query)
    else:
        results = Order.objects.all()

    context = {
        'order': results,
        'query': query,
    }
    return render(request, 'search_order.html', context)
#order_items
from . models import OrderItem
def search_order_item(request):
    query = request.GET.get('q', '')
    if query:
        results = OrderItem.objects.filter(order_item_id__icontains=query)
    else:
        results = OrderItem.objects.all()

    context = {
        'order_item': results,
        'query': query,
    }
    return render(request, 'search_order_item.html', context)
#staff
from . models import StaffMaster
def search_staff(request):
    query = request.GET.get('q', '')
    if query:
        results = StaffMaster.objects.filter(staff_role__icontains=query)
    else:
        results = StaffMaster.objects.all()

    context = {
        'staff': results,
        'query': query,
    }
    return render(request, 'search_staff.html', context)

#update masters
#catogory 
from django.shortcuts import render, get_object_or_404, redirect
from .models import CatogoryMaster
from . forms import CatogoryForm
def edit_catogory(request, catogory_id):
    catogory = get_object_or_404(CatogoryMaster, id=catogory_id)

    if request.method == 'POST':
        form = CatogoryForm(request.POST, instance=catogory)  
        if form.is_valid():  
            form.save()  
            messages.success(request, "Category updated successfully!")
            return redirect('display_catogory')
    else:
        form = CatogoryForm(instance=catogory)  
    return render(request, 'edit_catogory.html', {'form': form, 'catogory': catogory})
def catogory_all_details(request):
    ob=CatogoryMaster.objects.all().values()
    context={
        'data':ob
        }
    temp=loader.get_template('catogory_all_details.html')
    return HttpResponse(temp.render(context,request))   

#customer
from . models import Customer
from . forms import CustomerForm
def edit_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=catogory)  
        if form.is_valid():  
            form.save()  
            messages.success(request, "Customer updated successfully!")
            return redirect('customer_list')
    else:
        form = CustomerForm(instance=customer)  
    return render(request, 'edit_customer.html', {'form': form, 'customer': customer})
def customer_all_details(request):
    ob=Customer.objects.all().values()
    context={
        'data':ob
        }
    temp=loader.get_template('customer_all_details.html')
    return HttpResponse(temp.render(context,request))   
