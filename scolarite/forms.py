from decimal import Decimal
from django import forms
from django.contrib.auth import get_user_model

from .models import Grade, Module, Student

User = get_user_model()


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "matricule",
            "last_name",
            "first_name",
            "birth_date",
            "email",
            "level",
        ]
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_matricule(self):
        value = (self.cleaned_data.get("matricule") or "").strip().upper()
        if not value:
            raise forms.ValidationError("Le matricule est obligatoire.")
        return value


class ModuleForm(forms.ModelForm):
    class Meta:
        model = Module
        fields = ["code", "title", "coefficient", "teacher"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Limite la liste déroulante aux enseignants (si le profil existe)
        teachers_qs = User.objects.filter(profile__role="TEACHER").order_by("username")
        if teachers_qs.exists():
            self.fields["teacher"].queryset = teachers_qs

    def clean_code(self):
        value = (self.cleaned_data.get("code") or "").strip().upper()
        if not value:
            raise forms.ValidationError("Le code du module est obligatoire.")
        return value

    def clean_coefficient(self):
        coef = self.cleaned_data.get("coefficient")
        if coef is None or coef <= 0:
            raise forms.ValidationError("Le coefficient doit être strictement positif.")
        return coef


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ["student", "module", "score"]

    def __init__(self, *args, teacher=None, **kwargs):
        super().__init__(*args, **kwargs)
        if teacher is not None:
            self.fields["module"].queryset = Module.objects.filter(teacher=teacher)

    def clean_score(self):
        score = self.cleaned_data.get("score")
        if score is None:
            raise forms.ValidationError("La note est obligatoire.")
        if score < Decimal("0.00") or score > Decimal("20.00"):
            raise forms.ValidationError("La note doit être comprise entre 0 et 20.")
        return score