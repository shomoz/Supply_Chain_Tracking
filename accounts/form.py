from django import forms

class RegistrationForm(forms.Form):

    ROLES=[
        ('customer','Customer'),
        ('supplier','Supplier'),
        ('warehouse','Warehouse')
    ]

    role=forms.ChoiceField(choices=ROLES)
    name= forms.CharField(max_length=30)
    email=forms.EmailField()
    phone_number=forms.CharField(max_length=10)
    address=forms.CharField(widget=forms.Textarea,max_length=100)
    city=forms.CharField(max_length=10)
    pin_code = forms.CharField(max_length=6)
    password=forms.CharField(widget=forms.PasswordInput)
    Confirm_Password=forms.CharField(widget=forms.PasswordInput)

class LoginForm(forms.Form):
    ROLES=[
            ('customer','Customer'),
            ('supplier','Supplier'),
            ('warehouse','Warehouse')
        ]
    
    role=forms.ChoiceField(choices=ROLES)
    name= forms.CharField(max_length=30)
    email=forms.EmailField()
    phone_number=forms.CharField(max_length=10)
    password=forms.CharField(widget=forms.PasswordInput)