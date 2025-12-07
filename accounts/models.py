# models.py
from django.db import models
from django.contrib.auth.models import User
from django.db import models


class TimeStampMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        abstract = True




class FarmerDetails(TimeStampMixin, models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True)
    full_name = models.CharField(max_length=255, null=True, blank=True)
    farm_name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    farm_address = models.CharField(max_length=500, null=True, blank=True)
    personal_address = models.CharField(max_length=500, null=True, blank=True)
    farm_area = models.CharField(max_length=255, null=True, blank=True)  # Made nullable
    contact_number = models.CharField(max_length=15, null=True, blank=True)
    farm_location = models.CharField(max_length=255, default='Unknown')  # Define default value
    role_id = models.IntegerField(default=2) 
    status = models.CharField(max_length=20, default='active')



    def __str__(self):
        return self.full_name  

class CustomerDetails(TimeStampMixin, models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Link to the User model
    full_name = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.CharField(max_length=255, default="Not Provided")  
    role_id = models.IntegerField(default=3)  # Use IntegerField instead of CharField
    status = models.CharField(max_length=20, default='active')


    def __str__(self):
        return self.full_name
    


class ListItem(TimeStampMixin, models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    product_category = models.CharField(max_length=255)
    item_name = models.CharField(max_length=255)
    measurement_unit = models.CharField(max_length=100)
    item_quantity = models.FloatField()
    item_price = models.FloatField()
    item_quality = models.CharField(max_length=100)
    contact_info = models.CharField(max_length=20)
    farm_location = models.CharField(max_length=1000)
    description_about_item = models.TextField()
    status = models.CharField(max_length=20, default='active')


    def __str__(self):
        return self.item_name


class ProductImage(TimeStampMixin, models.Model):
    product = models.ForeignKey(ListItem, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="product_images/")

    def __str__(self):
        return f"{self.product.item_name} Image"
    

class CreateCategory(TimeStampMixin, models.Model):
    category_name = models.CharField(max_length=255)
    description = models.CharField(max_length=1000)
    status = models.CharField(max_length=20, default='active')
    category_image = models.ImageField(upload_to='category_images/', null=True, blank=True)

    def __str__(self):
        return self.category_name



class RequestCategory(TimeStampMixin, models.Model):
    farmer_id = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    category_name = models.CharField(max_length=255)
    itmes_under_category = models.CharField(max_length=255)
    category_image = models.ImageField(upload_to='request_category_images/', null=True, blank=True)
    description = models.TextField()
    status = models.CharField(max_length=20, default="Inactive")


    def __str__(self):
        return self.category_name











