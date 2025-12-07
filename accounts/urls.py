from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path('', views.login_view, name='login'),
    path('signup', views.signup, name='signup'),

    path('admindashboard/',views.admin_dashboard, name='admindashboard'),
    path('farmerdashboard/',views.farmer_dashboard, name='farmerdashboard'),
    path('userdashboard/', views.user_dashboard, name='userdashboard'),


    # Farmer URL's
    path('accountProfile/', views.accountProfile, name='accountProfile'),
    path('list_productfarmer', views.list_productfarmer, name='list_productfarmer'),
    path('view_list_productfarmer/', views.view_list_productfarmer, name='view_list_productfarmer'),
    path('my_orders/', views.my_orders, name='my_orders'),
    path('view_categories/', views.view_categories, name='view_categories'),
    path('request_for_cetegory/', views.request_for_cetegory, name='request_for_cetegory'),
    path('transaction_history/', views.transaction_history, name='transaction_history'),

    # Admin URL's
    path('create_category/', views.create_category, name='create_category'),
    path('view_categories_reqeust/', views.view_categories_reqeust, name='view_categories_reqeust'),
    path('enroll_farmer/', views.enroll_farmer, name='enroll_farmer'),
    path('view_farmer/', views.view_farmer, name='view_farmer'),
    path('view_all_items/', views.view_all_items, name='view_all_items'),
    path('view_categoriesadmin/', views.view_categoriesadmin, name='view_categoriesadmin'),



]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
