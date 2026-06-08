from django.contrib import admin
from .models import Categoria, Produto, ImagemProduto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('nome',)} # Preenche o slug automaticamente enquanto digita o nome

# Permite adicionar fotos diretamente na página do produto
class ImagemProdutoInline(admin.TabularInline):
    model = ImagemProduto
    extra = 1 # Quantidade de campos de imagem em branco que aparecem por padrão

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'categoria', 'preco', 'data_criacao']
    list_filter = ['categoria', 'data_criacao']
    search_fields = ['nome', 'descricao']
    inlines = [ImagemProdutoInline]