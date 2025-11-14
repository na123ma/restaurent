from django.contrib import admin
from django . urls import path
from . import views

urlpatterns=[
    path('index_page/',views.index_page,name='index_page'),
    path('register/',views.register,name='register'),
    path('login/',views.user_login,name='login'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('restaurent_desc/',views.restaurent_desc,name='restaurent_desc'),
    path('restaurent/',views.restaurent,name='restaurent'),
    path('MenuItem/',views.MenuItem,name='MenuItem'),
    path('catogory/',views.catogory,name="catogory"),
    path('customer/',views.customer,name='customer'),
    path('orders/',views.orders,name='orders'),
    path('order_item/',views.order_item,name='order_item'),
    path('staff/',views.staff,name='staff'),

    path('menu_entry/', views.menu_entry, name='menu_entry'),
    path('displaymenu/', views.display_menu, name='displaymenu'), 
   

    path('catogoryentry/',views.catogoryentry,name='catogoryentry'),
    path('process_catogory/',views.process_catogory,name='process_catogory'),
    path('display_catogory/',views.display_catogory,name='display_catogory'),

    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.add_customer, name='add_customer'),

    path('order_list/', views.order_list, name='order_list'),
    path('orders/add/', views.add_order, name='add_order'),

    path('orderitems/', views.order_item_list, name='order_item_list'),
    path('orderitems/add/', views.add_order_item, name='add_order_item'),
    path('staff_entry/',views.staff_entry,name='staff_entry'),
    path('display_staff/',views.display_staff,name='display_staff'),

    #delete
    #menu
    path('delete1/<pk>',views.delete1,name='delete1'),
    path('delete_Menu/',views.delete_Menu,name='delete_Menu'), 
    #catogory
    path('delete2/<pk>',views.delete2,name='delete2'),
    path('delete_Catogory/',views.delete_Catogory,name='delete_Catogory'),
    #customer
    path('delete3/<int:pk>', views.delete3, name='delete3'),
    path('delete_Customer/',views.delete_Customer,name='delete_Customer'),
    #order
    path('delete4/<pk>',views.delete4,name='delete4'),
    path('delete_Order/',views.delete_Order,name='delete_Order'),
    #orderitem
    path('delete5/<pk>',views.delete5,name='delete5'),
    path('delete_orderItems/',views.delete_orderItems,name='delete_orderItems'),
    #staff
    path('delete6/<pk>',views.delete6,name='delete6'),
    path('delete_staff/',views.delete_staff,name='delete_staff'),
    #search
    #menu
    path('menu/search/', views.search_menu, name='search_menu'),
    path('catogory/search/',views.search_catogory,name='search_catogory'),
    path('customer/search/',views.search_customer,name='search_customer'),
    path('orders/search/',views.search_orders,name='search_orders'),
    path('order_item/search',views.search_order_item,name='search_order_item'),
    path('staff/search/',views.search_staff,name='search_staff'),
    #update
    path('edit2/<int:catogory_id>/',views.edit_catogory,name='edit_catogory'),
    path('catogory_all_details/',views.catogory_all_details,name='catogory_all_details'),
    #customer
    path('edit3/<int:customer_id>/',views.edit_customer,name='edit_customer'),
    path('customer_all_details/',views.customer_all_details,name='customer_all_details')
] 