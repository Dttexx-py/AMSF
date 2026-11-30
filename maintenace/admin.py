from django.contrib import admin

# Register your models here.
from .models import Part
from .models import Airplane
admin.site.register(Part)
admin.site.register(Airplane)
