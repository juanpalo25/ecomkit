from django import forms

class CheckoutForm(forms.Form):
    name = forms.CharField(label="Nombre", max_length=120)
    email = forms.EmailField(label="Email")
    address = forms.CharField(label="Dirección", widget=forms.Textarea(attrs={"rows": 3}))