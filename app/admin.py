from django.contrib import admin
from .models import (
    Orgao,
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

# Registre os modelos no painel de administração
admin.site.register(Orgao)
admin.site.register(Servico, ServicoAdmin) 
admin.site.register(Requerimento)
admin.site.register(PessoaFisica)
admin.site.register(PessoaJuridica)
admin.site.register(Procurador)
admin.site.register(Imovel)
admin.site.register(DocumentoAnexado)