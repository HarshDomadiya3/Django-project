from django import forms
from.models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields="__all__"
        # fields=['first_name']


    def clean_first_name(self):
        name = self.cleaned_data.get('first_name')
        if not name:
            raise forms.ValidationError("This field is required.") 
        if len(name) < 3:
            raise forms.ValidationError("First name must be at least 3 characters long.")
        return name
    def clean_last_name(self):
        name=self.cleaned_data.get('last_name')
        if not name:
            raise forms.ValidationError("This field is required.")
        if len(name)<3:
            raise forms.ValidationError("Laast name must be at least 3 character long.")
        return name
    def clean(self):
        cleaned_data=super().clean()
        first_name=cleaned_data.get('first_name')
        last_name=cleaned_data.get('last_name')
        
        if first_name==last_name:
            raise forms.ValidationError("First name and Last name cannot be the same.")
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age <= 0:
            raise forms.ValidationError("Age must be a positive number.")

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if'@'not in email or  not email.endswith(".com"):
            raise forms.ValidationError("Email must end with .com")
        return email
    def clean_contact(self):
        contact = self.cleaned_data.get('contact')
        if not contact.isdigit():
            raise forms.ValidationError("Contact must contain only numbers.")
        if len(contact) != 10:
            raise forms.ValidationError("Contact must be exactly 10 digits long.")
        if contact == contact[0] * 10:
            raise forms.ValidationError("Contact number cannot have all same digits.")
        return contact
   