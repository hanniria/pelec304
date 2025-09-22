from django.contrib import admin
from .models import  Account,Mothers_details,Fathers_detail,Guardian_detail,Adviser_detail,Sub_Teacher_detail

# admin.site.register(TestingDatabase)
admin.site.register(Mothers_details)
admin.site.register(Fathers_detail)
admin.site.register(Guardian_detail)
admin.site.register(Adviser_detail)
admin.site.register(Sub_Teacher_detail)
