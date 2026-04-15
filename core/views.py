from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages, auth
from django.contrib.auth.decorators import login_required
from django.urls import reverse

from .forms import (
    RegistrationForm, LoginForm, ProfileForm, ExamenForm,
    SavoirForm, DeclarationForm, DonForm
)
from .models import User, Profile, Examen, Savoir, DeclarationSuspect, Don
from .helper import slider


def index(request):
    return render(request, 'client/index.html', {'title': 'Accueil', 'slider': slider})


def stats(request):
    return render(request, 'client/stats.html')


@login_required
def examen(request):
    form = ExamenForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            Examen.objects.create(
                user=request.user,
                age=form.cleaned_data['age'],
                sexe=form.cleaned_data['sexe'],
                touxrecente=form.cleaned_data['touxrecente'],
                respirer=form.cleaned_data['respirer'],
                fievreSensation=form.cleaned_data['fievreSensation'],
                fievre=form.cleaned_data['fievre'],
                malGorge=form.cleaned_data['malGorge'],
                impossibiliteManger=form.cleaned_data['impossibiliteManger'],
                courbatures=form.cleaned_data['courbatures'],
                perteOrdorat=form.cleaned_data['perteOrdorat'],
                diarrhee=form.cleaned_data['diarrhee'],
                maladieConnu=form.cleaned_data['maladieConnu'],
            )
            messages.info(request, "Super ! Vous avez bien rempli vous recevrez un mail avec les résultats")
            return redirect(reverse('examen'))
        else:
            messages.error(request, "Remplissez toutes les questions s'il vous plaît")
    return render(request, 'client/examen.html', {'form': form})


@login_required
def don(request):
    form = DonForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            Don.objects.create(user=request.user, descriptif=form.cleaned_data['descriptif'])
            messages.info(request, "Super ! Votre don a été pris en compte")
            return redirect(reverse('don'))
        else:
            messages.error(request, "Remplissez correctement svp")
    return render(request, 'client/DonForm.html', {'form': form, 'titre': 'Faites un don'})


@login_required
def savoir(request):
    form = SavoirForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            Savoir.objects.create(
                user=request.user,
                modeTransmission=form.cleaned_data['modeTransmission'],
                animalCompagnie=form.cleaned_data['animalCompagnie'],
                maniereEviter=form.cleaned_data['maniereEviter'],
                personneTouche=form.cleaned_data['personneTouche'],
                alcool=form.cleaned_data['alcool'],
                traitement=form.cleaned_data['traitement'],
                temps=form.cleaned_data['temps'],
                comparable=form.cleaned_data['comparable'],
                climat=form.cleaned_data['climat'],
                produitsContamine=form.cleaned_data['produitsContamine'],
            )
            messages.info(request, "Super ! Votre savoir a été pris en compte")
            return redirect(reverse('savoir'))
        else:
            messages.error(request, "Remplissez correctement svp")
    return render(request, 'client/savoir.html', {'form': form, 'titre': 'Testons vos connaissances'})


@login_required
def declaration(request):
    form = DeclarationForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            DeclarationSuspect.objects.create(
                user=request.user,
                descriptif=form.cleaned_data['descriptif'],
                lieu=form.cleaned_data['lieu'],
            )
            messages.info(request, "Super ! Votre declaration a été prise en compte")
            return redirect(reverse('declaration'))
        else:
            messages.error(request, "Remplissez correctement svp")
    return render(request, 'client/DonForm.html', {
        'form': form,
        'titre': 'Faites une déclaration (informez des cas suspects)'
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect(reverse('profile'))
    form = LoginForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = auth.authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user is None:
                messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")
                return redirect(reverse('login'))
            auth.login(request, user)
            next_page = request.GET.get('next', reverse('profile'))
            return redirect(next_page)
    return render(request, 'client/login.html', {'title': 'Sign In', 'form': form})


@login_required
def profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            request.user.username = form.cleaned_data['username']
            request.user.save()
            profile.email = form.cleaned_data['email']
            profile.adresse = form.cleaned_data['adresse']
            profile.telephone = form.cleaned_data['telephone']
            profile.save()
            messages.success(request, f"Votre profile est enregistré {request.user.username}")
    else:
        form = ProfileForm(initial={
            'username': request.user.username,
            'email': profile.email,
            'adresse': profile.adresse,
            'telephone': profile.telephone,
        })
    return render(request, 'client/form.html', {'form': form, 'titre': 'Mon Profile'})


def register(request):
    if request.user.is_authenticated:
        return redirect(reverse('profile'))
    form = RegistrationForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            messages.success(request, 'Vous vous êtes bien inscris !')
            return redirect(reverse('login'))
    return render(request, 'client/register.html', {'title': 'Register', 'form': form})


def logout_view(request):
    auth.logout(request)
    return redirect(reverse('login'))


# --- Vues d'administration ---

@login_required
def examen_liste(request):
    examens = Examen.objects.all()
    return render(request, 'admin/examens/liste.html', {'examens': examens})


@login_required
def examen_voir(request, id):
    examen = get_object_or_404(Examen, id=id)
    return render(request, 'admin/examens/voir.html', {'examen': examen})


@login_required
def don_liste(request):
    dons = Don.objects.all()
    return render(request, 'admin/dons/liste.html', {'dons': dons})


@login_required
def don_voir(request, id):
    don = get_object_or_404(Don, id=id)
    return render(request, 'admin/dons/voir.html', {'don': don})


@login_required
def declaration_liste(request):
    declarations = DeclarationSuspect.objects.all()
    return render(request, 'admin/declarations/liste.html', {'declarations': declarations})


@login_required
def declaration_voir(request, id):
    declaration = get_object_or_404(DeclarationSuspect, id=id)
    return render(request, 'admin/declarations/voir.html', {'declaration': declaration})


@login_required
def savoir_liste(request):
    savoirs = Savoir.objects.all()
    return render(request, 'admin/savoir/liste.html', {'savoirs': savoirs})


@login_required
def savoir_voir(request, id):
    savoir = get_object_or_404(Savoir, id=id)
    return render(request, 'admin/savoir/voir.html', {'savoir': savoir})
