from django.contrib import admin

from .models import Grade, Module, Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "matricule",
        "last_name",
        "first_name",
        "level",
        "email",
        "average_display",
        "status_display",
    )
    search_fields = ("matricule", "last_name", "first_name", "email")
    list_filter = ("level",)

    @admin.display(description="Moyenne")
    def average_display(self, obj):
        avg = obj.get_average()
        return f"{avg:.2f}" if avg is not None else "—"

    @admin.display(description="Statut")
    def status_display(self, obj):
        return obj.get_status()


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "coefficient", "teacher")
    search_fields = ("code", "title", "teacher__username")
    list_filter = ("coefficient",)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("student", "module", "score", "updated_at")
    search_fields = (
        "student__matricule",
        "student__last_name",
        "student__first_name",
        "module__code",
        "module__title",
    )
    list_filter = ("module",)