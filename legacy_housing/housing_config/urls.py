from django.contrib import admin
from django.urls import path
from students import views
from residences import views as residence_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('staff/', views.student_list, name='student_list'),
    path('staff/add/', views.student_add, name='student_add'),
    path('staff/edit/<int:id>/', views.student_edit, name='student_edit'),
    path('staff/delete/<int:id>/', views.student_delete, name='student_delete'),
    path('staff/applications/', views.application_list, name='application_list'),
    path('staff/applications/edit/<int:id>/', views.application_edit, name='application_edit'),
    path('staff/reservations/', views.reservation_list, name='reservation_list'),
       path('staff/agreements/', views.agreement_list, name='agreement_list'),
      path('staff/checkin/', views.checkin_list, name='checkin_list'),
      path('staff/invoices/', views.invoice_list, name='invoice_list'),
       path('staff/payments/', views.payment_list, name='payment_list'),
         path('staff/deposits/', views.deposit_list, name='deposit_list'),
          path('staff/maintenance/', views.maintenance_list, name='maintenance_list'),
          path('staff/interventions/', views.intervention_list, name='intervention_list'),
          path('staff/complaints/', views.complaint_list, name='complaint_list'),
          path('staff/residences/', residence_views.residence_list, name='residence_list'),
             path('staff/buildings/', residence_views.building_list, name='building_list'),
                 path('staff/floors/', residence_views.floor_list, name='floor_list'),
                path('staff/rooms/', residence_views.room_list, name='room_list'),
                 path('staff/apartments/', residence_views.apartment_list, name='apartment_list'),
                path('staff/common-spaces/', residence_views.common_space_list, name='common_space_list'),
                 path('staff/accommodation-types/', residence_views.accommodation_type_list, name='accommodation_type_list'),
                path('staff/tariffs/', residence_views.tariff_list, name='tariff_list'),
                path('staff/guarantors/', residence_views.guarantor_list, name='guarantor_list'),
]