from django.shortcuts import render, get_object_or_404
from .models import Categoria, Produto

def home(request):
    categorias = Categoria.objects.all()
    context = {
        'categorias': categorias,
    }
    return render(request, 'jampa_otakus/home.html', context) # Ajustado aqui!

def categoria_produtos(request, slug):
    categoria = get_object_or_404(Categoria, slug=slug)
    produtos = Produto.objects.filter(categoria=categoria)
    context = {
        'categoria': categoria,
        'produtos': produtos,
    }
    return render(request, 'jampa_otakus/categoria.html', context) # Ajustado aqui!

def detalhe_produto(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    return render(request, 'jampa_otakus/detalhe_produto.html', {'produto': produto}) # Ajustado aqui!