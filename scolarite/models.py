from decimal import Decimal
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_record",
        null=True,
        blank=True,
    )
    matricule = models.CharField(max_length=30, unique=True)
    last_name = models.CharField("Nom", max_length=100)
    first_name = models.CharField("Prénom", max_length=100)
    birth_date = models.DateField("Date de naissance", null=True, blank=True)
    email = models.EmailField(unique=True)
    level = models.CharField("Niveau", max_length=50)  # ex. "L2 INFO-ISIL"
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.matricule} - {self.last_name} {self.first_name}"

    def get_average(self):
        grades = self.grades.select_related("module").all()
        if not grades:
            return None
        total_weighted = sum(g.score * g.module.coefficient for g in grades)
        total_coef = sum(g.module.coefficient for g in grades)
        if total_coef == 0:
            return None
        return round(total_weighted / total_coef, 2)

    def get_status(self):
        avg = self.get_average()
        if avg is None:
            return "Non évalué"
        return "Admis" if avg >= Decimal("10.00") else "Ajourné"


class Module(models.Model):
    code = models.CharField("Code module", max_length=20, unique=True)
    title = models.CharField("Intitulé", max_length=150)
    coefficient = models.DecimalField(
        "Coefficient",
        max_digits=4,
        decimal_places=2,
        default=Decimal("1.00"),
        validators=[MinValueValidator(Decimal("0.50"))],
    )
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="taught_modules",
        verbose_name="Enseignant responsable",
    )

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} - {self.title} (coef {self.coefficient})"


class Grade(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="Étudiant",
    )
    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="Module",
    )
    score = models.DecimalField(
        "Note / 20",
        max_digits=4,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["student", "module"]
        constraints = [
            models.UniqueConstraint(
                fields=["student", "module"],
                name="unique_grade_per_student_module",
            )
        ]

    def __str__(self):
        return f"{self.student.matricule} - {self.module.code} : {self.score}/20"