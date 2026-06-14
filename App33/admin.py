from django.contrib import admin
from .models import AccessLog, Role, UserProfile


admin.site.register(AccessLog)
admin.site.register(UserProfile)
admin.site.register(Role)