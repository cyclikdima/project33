from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from App33.models import Role, UserProfile


class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        guest_role, _ = Role.objects.get_or_create(name="guest")

        username = "guest"
        password = "123456"
        email = "guest@test.com"

        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email}
        )

        if not created:
            user.email = email

        user.set_password(password)
        user.save()

        profile, _ = UserProfile.objects.get_or_create(user=user)

        profile.phone = "0000000000"
        profile.role = guest_role
        profile.save()
