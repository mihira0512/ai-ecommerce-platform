import json
from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    preferences_json = models.TextField(default='{}', blank=True)  # Stores JSON string
    theme = models.CharField(max_length=10, default='light', choices=[('light', 'Light'), ('dark', 'Dark')])
    recently_viewed_json = models.TextField(default='[]', blank=True)  # Stores JSON string
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Profiles'

    def __str__(self):
        return f"{self.user.username}'s profile"
    
    # --------- JSON HELPERS ----------
    @property
    def preferences(self):
        """Helper to parse preferences JSON string"""
        try:
            return json.loads(self.preferences_json)
        except:
            return {}
    
    @preferences.setter
    def preferences(self, value):
        """Helper to set preferences as JSON string"""
        self.preferences_json = json.dumps(value)
    
    @property
    def recently_viewed(self):
        """Helper to parse recently_viewed JSON string"""
        try:
            return json.loads(self.recently_viewed_json)
        except:
            return []
    
    @recently_viewed.setter
    def recently_viewed(self, value):
        """Helper to set recently_viewed as JSON string"""
        self.recently_viewed_json = json.dumps(value)


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
