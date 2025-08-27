from django.contrib import admin

from .models import (
    Orgao,
    Taxas,
    EventosENoticias,
    Categoria,
    InformacoesServico, 
    Servico, 
    Requerimento, 
    PessoaFisica, 
    PessoaJuridica, 
    Procurador, 
    Imovel, 
    DocumentoAnexado
    )

# Adicione a classe para o formulário inline
class InformacoesServicoInline(admin.StackedInline):
    model = InformacoesServico

# Crie uma classe Admin para o modelo Servico e adicione o inline
class ServicoAdmin(admin.ModelAdmin):
    inlines = [InformacoesServicoInline]
    
# Registra a nova classe de categoria
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)

# O decorador já faz o registro da classe EventosENoticias
@admin.register(EventosENoticias)
class EventosENoticiasAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'orgao', 'categoria', 'data_publicacao')
    search_fields = ('titulo', 'conteudo')
    list_filter = ('orgao', 'categoria', 'data_publicacao',)

admin.site.register(Orgao)
admin.site.register(Taxas)
admin.site.register(Servico, ServicoAdmin)
admin.site.register(Requerimento)
admin.site.register(PessoaFisica)
admin.site.register(PessoaJuridica)
admin.site.register(Procurador)
admin.site.register(Imovel)
admin.site.register(DocumentoAnexado)

# admin.site.register(InformacoesServico)