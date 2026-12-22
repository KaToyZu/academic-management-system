import csv
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import GradeForm, ModuleForm, StudentForm
from .models import Grade, Module, Student

User = get_user_model()


def _get_role(user):
    profile = getattr(user, "profile", None)
    return getattr(profile, "role", None)


def _require_roles(*roles):
    def decorator(view_func):
        @login_required
        def _wrapped(request, *args, **kwargs):
            role = _get_role(request.user)
            if not request.user.is_superuser and role not in roles:
                raise PermissionDenied("Accès réservé à ce rôle.")
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator


@login_required
def dashboard_redirect(request):
    role = _get_role(request.user)
    if request.user.is_superuser or role == "ADMIN":
        return redirect("scolarite:dashboard_admin")
    if role == "TEACHER":
        return redirect("scolarite:dashboard_teacher")
    if role == "STUDENT":
        return redirect("scolarite:dashboard_student")
    raise PermissionDenied("Rôle non configuré.")


@_require_roles("ADMIN")
def dashboard_admin(request):
    context = {
        "students_count": Student.objects.count(),
        "modules_count": Module.objects.count(),
        "teachers_count": User.objects.filter(profile__role="TEACHER").count(),
        "grades_count": Grade.objects.count(),
        "recent_grades": Grade.objects.select_related("student", "module")[:10],
    }
    return render(request, "scolarite/dashboard_admin.html", context)


@_require_roles("TEACHER")
def dashboard_teacher(request):
    modules = Module.objects.filter(teacher=request.user).prefetch_related("grades__student")
    grades = Grade.objects.filter(module__teacher=request.user).select_related("student", "module")
    context = {
        "modules": modules,
        "modules_count": modules.count(),
        "grades_count": grades.count(),
        "recent_grades": grades[:10],
    }
    return render(request, "scolarite/dashboard_teacher.html", context)


@_require_roles("STUDENT")
def dashboard_student(request):
    student = Student.objects.filter(user=request.user).first()
    grades = (
        Grade.objects.filter(student=student).select_related("module")
        if student
        else Grade.objects.none()
    )
    context = {
        "student": student,
        "grades": grades,
        "average": student.get_average() if student else None,
        "status": student.get_status() if student else "Non évalué",
    }
    return render(request, "scolarite/dashboard_student.html", context)


# --- CRUD Étudiants (Admin) ---

@_require_roles("ADMIN")
def student_list(request):
    q = (request.GET.get("q") or "").strip()
    students = Student.objects.all()
    if q:
        students = students.filter(
            Q(matricule__icontains=q)
            | Q(last_name__icontains=q)
            | Q(first_name__icontains=q)
            | Q(level__icontains=q)
        )
    return render(request, "scolarite/student_list.html", {"students": students, "q": q})


@_require_roles("ADMIN")
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Étudiant ajouté avec succès.")
        return redirect("scolarite:student_list")
    return render(request, "scolarite/form_page.html", {"form": form, "title": "Ajouter un étudiant"})


@_require_roles("ADMIN")
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Étudiant mis à jour.")
        return redirect("scolarite:student_list")
    return render(request, "scolarite/form_page.html", {"form": form, "title": "Modifier l'étudiant"})


@_require_roles("ADMIN")
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Étudiant supprimé.")
        return redirect("scolarite:student_list")
    return render(request, "scolarite/confirm_delete.html", {"object": student, "title": "Supprimer l'étudiant"})


# --- CRUD Modules (Admin) ---

@_require_roles("ADMIN")
def module_list(request):
    modules = Module.objects.select_related("teacher").all()
    return render(request, "scolarite/module_list.html", {"modules": modules})


@_require_roles("ADMIN")
def module_create(request):
    form = ModuleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Module ajouté.")
        return redirect("scolarite:module_list")
    return render(request, "scolarite/form_page.html", {"form": form, "title": "Ajouter un module"})


@_require_roles("ADMIN")
def module_update(request, pk):
    module = get_object_or_404(Module, pk=pk)
    form = ModuleForm(request.POST or None, instance=module)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Module mis à jour.")
        return redirect("scolarite:module_list")
    return render(request, "scolarite/form_page.html", {"form": form, "title": "Modifier le module"})


@_require_roles("ADMIN")
def module_delete(request, pk):
    module = get_object_or_404(Module, pk=pk)
    if request.method == "POST":
        module.delete()
        messages.success(request, "Module supprimé.")
        return redirect("scolarite:module_list")
    return render(request, "scolarite/confirm_delete.html", {"object": module, "title": "Supprimer le module"})


# --- Notes (Admin & Enseignant) ---

@_require_roles("ADMIN", "TEACHER")
def grade_list(request):
    role = _get_role(request.user)
    grades = Grade.objects.select_related("student", "module")
    if not request.user.is_superuser and role == "TEACHER":
        grades = grades.filter(module__teacher=request.user)
    return render(request, "scolarite/grade_list.html", {"grades": grades})


@_require_roles("ADMIN", "TEACHER")
def grade_upsert(request, pk=None):
    role = _get_role(request.user)
    teacher_filter = request.user if (not request.user.is_superuser and role == "TEACHER") else None

    instance = get_object_or_404(Grade, pk=pk) if pk else None
    if instance and teacher_filter and instance.module.teacher != teacher_filter:
        raise PermissionDenied("Vous ne pouvez modifier que les notes de vos modules.")

    form = GradeForm(request.POST or None, instance=instance, teacher=teacher_filter)
    if request.method == "POST" and form.is_valid():
        student = form.cleaned_data["student"]
        module = form.cleaned_data["module"]
        score = form.cleaned_data["score"]

        if instance:
            form.save()
        else:
            Grade.objects.update_or_create(
                student=student,
                module=module,
                defaults={"score": score},
            )
        messages.success(request, "Note enregistrée.")
        return redirect("scolarite:grade_list")

    return render(request, "scolarite/form_page.html", {"form": form, "title": "Saisir / Modifier une note"})


@_require_roles("ADMIN", "TEACHER")
def grade_delete(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    role = _get_role(request.user)
    if not request.user.is_superuser and role == "TEACHER" and grade.module.teacher != request.user:
        raise PermissionDenied("Suppression non autorisée.")
    if request.method == "POST":
        grade.delete()
        messages.success(request, "Note supprimée.")
        return redirect("scolarite:grade_list")
    return render(request, "scolarite/confirm_delete.html", {"object": grade, "title": "Supprimer la note"})


# --- Relevé de notes & Export CSV ---

@login_required
def transcript_view(request, pk):
    student = get_object_or_404(Student, pk=pk)
    role = _get_role(request.user)
    is_admin = request.user.is_superuser or role == "ADMIN"
    is_owner = role == "STUDENT" and student.user_id == request.user.id
    if not (is_admin or is_owner):
        raise PermissionDenied("Vous ne pouvez consulter que votre propre relevé.")

    grades = student.grades.select_related("module").all()
    context = {
        "student": student,
        "grades": grades,
        "average": student.get_average(),
        "status": student.get_status(),
    }
    return render(request, "scolarite/transcript.html", context)


@login_required
def transcript_csv(request, pk):
    student = get_object_or_404(Student, pk=pk)
    role = _get_role(request.user)
    is_admin = request.user.is_superuser or role == "ADMIN"
    is_owner = role == "STUDENT" and student.user_id == request.user.id
    if not (is_admin or is_owner):
        raise PermissionDenied("Export non autorisé.")

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="releve_{student.matricule}.csv"'
    writer = csv.writer(response)
    writer.writerow(["Module", "Intitulé", "Coefficient", "Note / 20"])
    for g in student.grades.select_related("module").all():
        writer.writerow([g.module.code, g.module.title, g.module.coefficient, g.score])
    writer.writerow([])
    writer.writerow(["Moyenne générale", student.get_average() or "", "Statut", student.get_status()])
    return response