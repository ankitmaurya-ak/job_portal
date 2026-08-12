from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={'class':'form-control'}
        )
    )

    role = forms.ChoiceField(
        choices=(
            ('candidate','Candidate'),
            ('recruiter','Recruiter')
        ),
        widget=forms.Select(
            attrs={'class':'form-select'}
        )
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'role',
            'password1',
            'password2'
        ]

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'class':'form-control'
            })


from .models import UserProfile

class ProfileForm(forms.ModelForm):

    class Meta:

        model = UserProfile

        fields = [
            'phone',
            'location',
            'skills',
            'bio',
            'profile_image',
            'resume'
        ]

        widgets = {

            'phone': forms.TextInput(
                attrs={'class':'form-control'}
            ),

            'location': forms.TextInput(
                attrs={'class':'form-control'}
            ),

            'skills': forms.Textarea(
                attrs={
                    'class':'form-control',
                    'rows':3
                }
            ),

            'bio': forms.Textarea(
                attrs={
                    'class':'form-control',
                    'rows':4
                }
            )

        }