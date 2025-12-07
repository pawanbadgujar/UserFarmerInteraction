from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import SignupForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .models import FarmerDetails, CustomerDetails,ProductImage,ListItem,FarmerDetails,CreateCategory,RequestCategory
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.contrib import messages   

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)  

            if user.is_superuser:
                return redirect('admindashboard')  
            elif hasattr(user, 'farmerdetails'):
                return redirect('farmerdashboard')  
            else:
                return redirect('userdashboard') 
        else:
            return render(request, "Others/login.html", {"form": form, "error": "Invalid username or password"})

    else:
        form = AuthenticationForm()

    return render(request, "Others/login.html", {"form": form})

def signup(request):

    if request.method == "POST":

        role = request.POST.get("role")
        full_name = request.POST.get("name")
        email = request.POST.get("email")
        contact_number = request.POST.get("contact_no")
        address = request.POST.get("address")
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = User.objects.create(
            username=username,
            email=email,
            first_name=full_name or "",
            password=make_password(password)
        )

        if role == "Farmer":
            FarmerDetails.objects.create(
                user=user,
                full_name=full_name,
                email=email,
                contact_number=contact_number,
                personal_address=address,
                farm_area=request.POST.get("farm_area"),
                farm_name=request.POST.get("farm_name"),
                farm_address=request.POST.get("farm_address"),
                farm_location="Unknown",
                role_id=2
            )

        elif role == "Customer":
            CustomerDetails.objects.create(
                user=user,
                full_name=full_name,
                email=email,
                contact_number=contact_number,
                address=address,
                role_id=3
            )

        return redirect("login")

    return render(request, "Others/signup.html")


def list_productfarmer(request):

    categories = CreateCategory.objects.filter(status="active")  

    if request.method == "POST":
        try:

            product_category = request.POST.get("product_category")
            item_name = request.POST.get("item_name")
            measurement_unit = request.POST.get("measurement_unit")
            item_quantity = request.POST.get("item_quantity")
            item_price = request.POST.get("item_price")
            contact_info = request.POST.get("contact_info")
            item_quality = request.POST.get("item_quality")

            farm_location = request.POST.get("farm_location") or request.POST.get("manual_location")

            description_about_item = request.POST.get("description_about_item")

            item_photos = request.FILES.getlist("item_photos[]")

            if not product_category or not item_name or not item_quantity:
                messages.error(request, "Please fill all required fields.")
                return redirect("list_productfarmer")

            product = ListItem.objects.create(
                user=request.user,
                product_category=product_category,
                item_name=item_name,
                measurement_unit=measurement_unit,
                item_quantity=item_quantity,
                item_price=item_price,
                contact_info=contact_info,
                farm_location=farm_location,
                description_about_item=description_about_item,
                item_quality=item_quality
            )

            # Save images
            for photo in item_photos:
                ProductImage.objects.create(product=product, image=photo)

            messages.success(request, "Product listed successfully!")  # SUCCESS MESSAGE
            return redirect("list_productfarmer")

        except Exception as e:
            messages.error(request, f"Error occurred: {str(e)}")  # ERROR MESSAGE
            return redirect("list_productfarmer")

    return render(request, 'Farmer/FarmerItems/list_productsfarmer.html', {'categories' : categories})



@login_required
def admin_dashboard(request):
    return render(request, 'Dashboards/admin-dashboard.html')

@login_required
def farmer_dashboard(request):
    user = request.user

    context = {
            'user_name' : user.first_name or user.username 
    }

    return render(request, 'Dashboards/farmer_dashboard.html', context)

@login_required
def user_dashboard(request):
    return render(request, 'Dashboards/user_dashboard.html')


def create_category(request):

    if request.method == "POST":
        try:
            category_name = request.POST.get("category_name")
            description = request.POST.get("description")
            status = request.POST.get("status", "active")
            category_image = request.FILES.get("category_image")

            # Save to database
            CreateCategory.objects.create(
                category_name=category_name,
                description=description,
                status=status,
                category_image=category_image
            )

            messages.success(request, "Category created successfully!")
            return redirect('create_category')

        except Exception as e:
            messages.error(request, f"Error occurred: {str(e)}")
            return redirect('create_category')
    
    return render(request, 'Admin/Category/create_category.html')




def accountProfile(request):
    return render(request, 'Others/accountprofile.html')


def view_list_productfarmer(request):

    listed_items = ListItem.objects.all()

    return render(
        request,
        'Farmer/FarmerItems/view_list_productfarmer.html',
        {'listedItems': listed_items}
    )


def my_orders(request):
    return render(request, 'Farmer/FarmerOrders/my_orders.html')


def view_categories(request):
    categories = CreateCategory.objects.filter(status="active")
    return render(request, 'Farmer/Category/view_categories.html', {'categories': categories})


def request_for_cetegory(request):

    if request.method == "POST":
        try:
            user = request.user
            category_name = request.POST.get("category_name")
            itmes_under_category = request.POST.get("itmes_under_category")
            description = request.POST.get("description")

            category_image = request.FILES.get("category_image")

            RequestCategory.objects.create(
                farmer_id=user,
                category_name=category_name,
                itmes_under_category=itmes_under_category,
                category_image=category_image,
                description=description
            )

            messages.success(request, "Category Request Sent Successfully!")
            return redirect('request_for_cetegory')

        except Exception as e:
            messages.error(request, f"Error Occurred: {str(e)}")
            return redirect('request_for_cetegory')

    return render(request, 'Farmer/Category/request_for_cetegory.html')



def transaction_history(request):
    return render(request, 'Farmer/Transaction/transaction_history.html')


def view_categories_reqeust(request):
    return render(request, 'Admin/Category/view_categories_reqeust.html')

def enroll_farmer(request):
    return render(request, 'Admin/Farmer/enroll_farmer.html')

def view_farmer(request):
    return render(request, 'Admin/Farmer/view_farmer.html')


def view_all_items(request):
    return render(request, 'Admin/Items/view_all_items.html')


def view_categoriesadmin(request):
    categories = CreateCategory.objects.filter(status="active")
    return render(request, 'Admin/Category/view_categoriesadmin.html', {'categories': categories})

