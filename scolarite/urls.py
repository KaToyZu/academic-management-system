from django.urls import path

from . import views

app_name = "scolarite"

urlpatterns = [
    path("", views.dashboard_redirect, name="redirect_dashboard"),
    path("dashboard/admin/", views.dashboard_admin, name="dashboard_admin"),
    path("dashboard/teacher/", views.dashboard_teacher, name="dashboard_teacher"),
    path("dashboard/student/", views.dashboard_student, name="dashboard_student"),
    # Étudiants
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.student_create, name="student_create"),
    path("students/<int:pk>/edit/", views.student_update, name="student_update"),
    path("students/<int:pk>/delete/", views.student_delete, name="student_delete"),
    # Modules
    path("modules/", views.module_list, name="module_list"),
    path("modules/add/", views.module_create, name="module_create"),
    path("modules/<int:pk>/edit/", views.module_update, name="module_update"),
    path("modules/<int:pk>/delete/", views.module_delete, name="module_delete"),
    # Notes
    path("grades/", views.grade_list, name="grade_list"),
    path("grades/add/", views.grade_upsert, name="grade_create"),
    path("grades/<int:pk>/edit/", views.grade_upsert, name="grade_update"),
    path("grades/<int:pk>/delete/", views.grade_delete, name="grade_delete"),
    # Relevé de notes
    path("students/<int:pk>/transcript/", views.transcript_view, name="transcript"),
    path("students/<int:pk>/transcript.csv", views.transcript_csv, name="transcript_csv"),
]