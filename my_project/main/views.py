from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

def omlet(request):
    count_person = int(request.GET.get('servings', 1))
    recipe = {k: v * count_person for k, v in DATA['omlet'].items()}
    context = {"data": recipe, "s": count_person}
    return render(request, 'omlet.html', context=context)

def pasta(request):
    count_person = int(request.GET.get('servings', 1))
    recipe = {k: v * count_person for k, v in DATA['pasta'].items()}
    context = {"data": recipe, "s": count_person}
    return render(request, 'pasta.html', context=context)

def buter(request):
    count_person = int(request.GET.get('servings', 1))
    recipe = {k: v * count_person for k, v in DATA['buter'].items()}
    context = {"data": recipe, "s": count_person}
    return render(request, 'buter.html', context=context)