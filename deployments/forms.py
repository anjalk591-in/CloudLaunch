
from django import forms
from .models import Deployment


class DeploymentForm(forms.ModelForm):

    class Meta:
        model = Deployment
        fields = ['project', 'version']

        widgets = {
            'project': forms.Select(
                attrs={'class': 'form-select'}
            ),
            'version': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: v1.0.0'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user:
            self.fields['project'].queryset = (
                self.fields['project'].queryset.filter(user=user)
            )
