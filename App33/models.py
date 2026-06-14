from django.db import models
from django.contrib.auth.models import User


class AccessLog(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    access_time = models.DateTimeField(auto_now_add=True)
    status_code = models.IntegerField()
    def __str__(self):
        if self.user:
            return f"{self.access_time} - {self.user.username} (id={self.user.id}) - (status={self.status_code})"
        return f"{self.access_time} - Guest - (status={self.status_code})"

class Role(models.Model):
    name = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name    

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    birth_date = models.DateField(null=True, blank=True)

    role = models.ForeignKey(Role, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        if self.user:
            return f"{self.user.username} (id={self.user.id}) (role={self.role})"
        return "No user"
        
        


 