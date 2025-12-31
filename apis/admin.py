from django.contrib import admin
from apis.models import Company,Employee
# Register your models here.

class CompanyAdmin(admin.ModelAdmin):
    list_display=('name','about','active')

admin.site.register(Company,CompanyAdmin)
admin.site.register(Employee)
