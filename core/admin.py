from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile, Examen, Savoir, DeclarationSuspect, Don

admin.site.register(User, UserAdmin)
admin.site.register(Profile)
admin.site.register(Examen)
admin.site.register(Savoir)
admin.site.register(DeclarationSuspect)
admin.site.register(Don)
