# forms.py
from django import forms
from django.contrib.auth.models import User
from .models import FarmerDetails, CustomerDetails

class SignupForm(forms.ModelForm):
    # Role selection field for Farmer or Customer
    role = forms.ChoiceField(choices=[('Farmer', 'Farmer'), ('Customer', 'Customer')], required=True)
    
    # Fields specific to Farmer
    farm_name = forms.CharField(required=False)
    farm_address = forms.CharField(required=False)
    contact_number = forms.CharField(required=False)
    
    # Fields specific to Customer
    full_name = forms.CharField(required=False)

    class Meta:
        model = User  # Link the form with the User model (for authentication)
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

    def save(self):
        # Save the User model (for login/authentication)
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])  # Hash password before saving
        user.save()  # Save to the auth_user table

        # Save FarmerDetails or CustomerDetails based on the role selected
        if self.cleaned_data['role'] == 'Farmer':
            farmer_details = FarmerDetails(
                user=user,
                farm_name=self.cleaned_data['farm_name'],
                farm_address=self.cleaned_data['farm_address'],
                contact_number=self.cleaned_data['contact_number'],
                email=self.cleaned_data['email'],
                role_id=2  # Role ID for Farmer
            )
            farmer_details.save()  # Save to FarmerDetails table

        elif self.cleaned_data['role'] == 'Customer':
            customer_details = CustomerDetails(
                user=user,
                full_name=self.cleaned_data['full_name'],
                contact_number=self.cleaned_data['contact_number'],
                email=self.cleaned_data['email'],
                role_id=3  # Role ID for Customer
            )
            customer_details.save()  # Save to CustomerDetails table

        return user  # Return the user object
