from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
import phonenumbers

from .helper import qSav, qEx

User = get_user_model()


class RegistrationForm(UserCreationForm):
    username = forms.CharField(label="Nom d'utilisateur")
    password1 = forms.CharField(label='Mot de passe', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Repeter le mot de passe', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Nom d'utilisateur existant")
        return username

    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        if password1 and len(password1) < 4:
            raise forms.ValidationError("Le mot de passe doit contenir au moins 4 caractères")
        return password1


class LoginForm(forms.Form):
    username = forms.CharField(label="Nom d'utilisateur")
    password = forms.CharField(label='Mot de passe', widget=forms.PasswordInput)


class ProfileForm(forms.Form):
    username = forms.CharField(label='Nom')
    adresse = forms.CharField(label='Adresse', required=False)
    email = forms.EmailField(label='Email', required=False)
    telephone = forms.CharField(label='Numéro de téléphone', required=False)

    def clean_telephone(self):
        phone = self.cleaned_data.get('telephone')
        if phone:
            try:
                p = phonenumbers.parse(phone)
                if not phonenumbers.is_valid_number(p):
                    raise forms.ValidationError('Numéro de téléphone invalide')
            except (phonenumbers.phonenumberutil.NumberParseException, ValueError):
                raise forms.ValidationError('Numéro de téléphone invalide')
        return phone


class ExamenForm(forms.Form):
    age = forms.IntegerField(label='Age')
    sexe = forms.ChoiceField(
        label=qEx["sexe"]["q"], choices=qEx["sexe"]["c"], widget=forms.RadioSelect)
    touxrecente = forms.ChoiceField(
        label=qEx["touxrecente"]["q"], choices=qEx["touxrecente"]["c"], widget=forms.RadioSelect)
    respirer = forms.ChoiceField(
        label=qEx["respirer"]["q"], choices=qEx["respirer"]["c"], widget=forms.RadioSelect)
    fievreSensation = forms.ChoiceField(
        label=qEx["fievreSensation"]["q"], choices=qEx["fievreSensation"]["c"], widget=forms.RadioSelect)
    fievre = forms.ChoiceField(
        label=qEx["fievre"]["q"], choices=qEx["fievre"]["c"], widget=forms.RadioSelect)
    malGorge = forms.ChoiceField(
        label=qEx["malGorge"]["q"], choices=qEx["malGorge"]["c"], widget=forms.RadioSelect)
    impossibiliteManger = forms.ChoiceField(
        label=qEx["impossibiliteManger"]["q"], choices=qEx["impossibiliteManger"]["c"], widget=forms.RadioSelect)
    courbatures = forms.ChoiceField(
        label=qEx["courbatures"]["q"], choices=qEx["courbatures"]["c"], widget=forms.RadioSelect)
    perteOrdorat = forms.ChoiceField(
        label=qEx["perteOrdorat"]["q"], choices=qEx["perteOrdorat"]["c"], widget=forms.RadioSelect)
    diarrhee = forms.ChoiceField(
        label=qEx["diarrhee"]["q"], choices=qEx["diarrhee"]["c"], widget=forms.RadioSelect)
    maladieConnu = forms.ChoiceField(
        label=qEx["maladieConnu"]["q"], choices=qEx["maladieConnu"]["c"], widget=forms.RadioSelect)


class SavoirForm(forms.Form):
    modeTransmission = forms.ChoiceField(
        label=qSav["modeTransmission"]["q"], choices=qSav["modeTransmission"]["c"], widget=forms.RadioSelect)
    animalCompagnie = forms.ChoiceField(
        label=qSav["animalCompagnie"]["q"], choices=qSav["animalCompagnie"]["c"], widget=forms.RadioSelect)
    maniereEviter = forms.ChoiceField(
        label=qSav["maniereEviter"]["q"], choices=qSav["maniereEviter"]["c"], widget=forms.RadioSelect)
    personneTouche = forms.ChoiceField(
        label=qSav["personneTouche"]["q"], choices=qSav["personneTouche"]["c"], widget=forms.RadioSelect)
    alcool = forms.ChoiceField(
        label=qSav["alcool"]["q"], choices=qSav["alcool"]["c"], widget=forms.RadioSelect)
    traitement = forms.ChoiceField(
        label=qSav["traitement"]["q"], choices=qSav["traitement"]["c"], widget=forms.RadioSelect)
    temps = forms.ChoiceField(
        label=qSav["temps"]["q"], choices=qSav["temps"]["c"], widget=forms.RadioSelect)
    comparable = forms.ChoiceField(
        label=qSav["comparable"]["q"], choices=qSav["comparable"]["c"], widget=forms.RadioSelect)
    climat = forms.ChoiceField(
        label=qSav["climat"]["q"], choices=qSav["climat"]["c"], widget=forms.RadioSelect)
    produitsContamine = forms.ChoiceField(
        label=qSav["produitsContamine"]["q"], choices=qSav["produitsContamine"]["c"], widget=forms.RadioSelect)


class DeclarationForm(forms.Form):
    lieu = forms.CharField(label="Le lieu de l'évènement", required=False)
    descriptif = forms.CharField(
        label="Que se passe t'il concrètement ?",
        widget=forms.Textarea,
        max_length=200
    )


class DonForm(forms.Form):
    descriptif = forms.CharField(
        label='Décrivez nous ce que vous aimeriez donner et grâce à votre adresse nous viendrons récupérer',
        widget=forms.Textarea,
        max_length=200
    )
