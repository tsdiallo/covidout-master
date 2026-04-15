from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'<User {self.username} {self.id}>'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    email = models.EmailField(max_length=120, blank=True)
    adresse = models.CharField(max_length=120, blank=True)
    telephone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f'<Profile de {self.user} {self.email} {self.adresse},{self.telephone}>'


class Examen(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='examens')
    created_at = models.DateTimeField(auto_now_add=True)

    age = models.CharField(max_length=12)
    sexe = models.CharField(max_length=12)
    touxrecente = models.CharField(max_length=12)
    respirer = models.CharField(max_length=12)
    fievreSensation = models.CharField(max_length=12)
    fievre = models.CharField(max_length=12)
    malGorge = models.CharField(max_length=12)
    impossibiliteManger = models.CharField(max_length=12)
    courbatures = models.CharField(max_length=12)
    perteOrdorat = models.CharField(max_length=12)
    diarrhee = models.CharField(max_length=12)
    maladieConnu = models.CharField(max_length=12)

    def __str__(self):
        return f'<Examen de {self.user}>'


class Savoir(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='savoirs')
    created_at = models.DateTimeField(auto_now_add=True)

    modeTransmission = models.CharField(max_length=12)
    animalCompagnie = models.CharField(max_length=12)
    maniereEviter = models.CharField(max_length=12)
    personneTouche = models.CharField(max_length=12)
    alcool = models.CharField(max_length=12)
    traitement = models.CharField(max_length=12)
    temps = models.CharField(max_length=12)
    comparable = models.CharField(max_length=12)
    climat = models.CharField(max_length=12)
    produitsContamine = models.CharField(max_length=12)

    def get_note(self):
        note = 0
        for attr, value in self.__dict__.items():
            if value == "V":
                note += 1
        return note

    def __str__(self):
        return f'<Savoir de {self.user}>'


class DeclarationSuspect(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='declarationSuspects')
    created_at = models.DateTimeField(auto_now_add=True)
    descriptif = models.TextField()
    lieu = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f'<Declaration de {self.user}>'


class Don(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='dons')
    created_at = models.DateTimeField(auto_now_add=True)
    descriptif = models.TextField()

    def __str__(self):
        return f'<Don de {self.user}>'
