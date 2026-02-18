from django.shortcuts import render
from .models import ServiseCategory, Mechanic, Servise


def index(request):
    servise_categories = ServiseCategory.objects.all()
    mechanics = Mechanic.objects.all()
    servises = Servise.objects.filter(is_available=True)

    context = {
        'servise_categories': servise_categories,
        'mechanics': mechanics,
        'servises': servises,
    }
    return render(request, 'app/index.html', context)


def service_by_category(request, category_id):
    servise_categories = ServiseCategory.objects.all()
    mechanics = Mechanic.objects.all()
    servises = Servise.objects.filter(
        category_id=category_id,
        is_available=True
    )

    context = {
        'servise_categories': servise_categories,
        'mechanics': mechanics,
        'servises': servises,
    }
    return render(request, 'app/index.html', context)


def servise_detail(request, pk):
    servise = Servise.objects.get(pk=pk)

    servises = Servise.objects.filter(
        mechanic=servise.mechanic,
        is_available=True
    )

    context = {
        "servise": servise,    
        "servises": servises     
    }

    return render(request, 'app/detail.html', context)


def servise_by_mechanic(request, mechanic_id):
    servise_categories = ServiseCategory.objects.all()
    mechanics = Mechanic.objects.all()
    servises = Servise.objects.filter(
        mechanic_id=mechanic_id,
        is_available=True
    )

    context = {
        'servise_categories': servise_categories,
        'mechanics': mechanics,
        'servises': servises,
    }
    return render(request, 'app/index.html', context)

