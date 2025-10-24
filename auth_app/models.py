from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # AbstractUser mein username, first_name, last_name, email, password
    # sab pehle se hote hain. Humein bas batana hai ki login email se hoga.
    
    # Email ko unique banate hain taaki do user same email na use kar sakein
    email = models.EmailField(unique=True)

    # Django ko batate hain ki login ke liye 'email' field use karna hai
    USERNAME_FIELD = 'email'
    
    # Superuser banate time 'username' zaroor poochna hai
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email