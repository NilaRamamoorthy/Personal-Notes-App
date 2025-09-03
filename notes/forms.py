from django import forms
from .models import Note,UserProfile

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content']



class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['avatar']
