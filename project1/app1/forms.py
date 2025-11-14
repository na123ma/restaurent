from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        help_texts = {
            'username': None,
            'password1': None,
            'password2': None,
        }

class SearchForm(forms.Form):
    query = forms.CharField(
        label="Search",
        widget=forms.TextInput(attrs={'placeholder': 'Searching...'})
    )
    
from django import forms
from .models import MenuMaster
from.models import CatogoryMaster
class MenuForm(forms.ModelForm):
    class Meta:
        model = MenuMaster
        fields = ['item_id', 'item_name', 'item_desc', 'item_price', 'item_image']

class CatogoryForm(forms.ModelForm):
    class Meta:
        model = CatogoryMaster
        fields = ['catogory_id','catogory_name']

from django import forms
from .models import Customer, Order, OrderItem,StaffMaster

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['user','name', 'phone', 'address']

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'total', 'status', 'delivery_type','order_time']

        widgets = {
            'order_time': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',  
                    'class': 'form-control',
                }
            ),
        }


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['order', 'item', 'qty', 'special_instructions']

class StaffForm(forms.ModelForm):
    class Meta:
        model = StaffMaster
        fields = ['staff_id', 'staff_name', 'staff_role', 'staff_email', 'staff_image']