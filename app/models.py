from django.db import models
from django.contrib.auth.models import User

# Opções para o status do requerimento
STATUS_CHOICES = [
    ('PENDENTE', 'Pendente'),
    ('EM_ANALISE', 'Em Análise'),
    ('CONCLUIDO', 'Concluído'),
    ('REJEITADO', 'Rejeitado'),
]

# Opções para o status de pagamento
STATUS_PAGAMENTO_CHOICES = [
    ('PENDENTE', 'Pendente'),
    ('PAGO', 'Pago'),
    ('ISENTO', 'Isento'),
]

class Orgao(models.Model):
    nome = models.CharField(max_length=200, unique=True)
    sigla = models.CharField(max_length=50, blank=True, null=True)
    site = models.URLField(max_length=200, blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome
    
class Categoria(models.Model):
    # Campo para o nome da categoria.
    nome = models.CharField(max_length=100)

    # Este método define a representação do objeto.
    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ['nome']


class Servico(models.Model):
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField()
    categoria = models.CharField(max_length=50)
    
    orgao = models.ForeignKey(
        'Orgao',
        on_delete=models.CASCADE,
        related_name='servicos'
    )
    
    taxas = models.ManyToManyField('Taxas', blank=True)
    
    def __str__(self):
        return self.nome

class InformacoesServico(models.Model):
    servico = models.OneToOneField(
        Servico,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='informacoes_detalhadas'
    )
    quem_pode_utilizar = models.TextField(
        verbose_name="Quem pode utilizar este serviço?",
        blank=True,
        null=True
    )
    quanto_tempo_leva = models.TextField(
        verbose_name="Quanto tempo leva?",
        blank=True,
        null=True
    )
    prioridade_atendimento = models.TextField(
        verbose_name="Prioridade de Atendimento",
        blank=True,
        null=True
    )
    canais_acesso = models.TextField(
        verbose_name="Canais de Acesso",
        blank=True,
        null=True
    )
    legislacao = models.TextField(
        verbose_name="Legislação",
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Informações para o serviço: {self.servico.nome}"
    
class EventosENoticias(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_publicacao = models.DateTimeField(auto_now_add=True)
    imagem = models.ImageField(upload_to='eventos_e_noticias_imagens/', blank=True, null=True)

    orgao = models.ForeignKey(Orgao, on_delete=models.CASCADE, related_name='eventos_e_noticias')
    
    # Adicionando o campo de categoria
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Evento e Notícia"
        verbose_name_plural = "Eventos e Notícias"
        ordering = ['-data_publicacao']

class Taxas(models.Model):
    nome = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nome} - R$ {self.valor}"

class Requerimento(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requerimentos_de_usuario')
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE, related_name='requerimentos_de_servico')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDENTE')
    data_solicitacao = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True, null=True)
    status_pagamento = models.CharField(max_length=15, choices=STATUS_PAGAMENTO_CHOICES, default='PENDENTE')

    def __str__(self):
        return f"Requerimento #{self.id} para {self.servico.nome}"

class PessoaFisica(models.Model):
    requerimento = models.OneToOneField(
        'Requerimento',
        on_delete=models.CASCADE,
        related_name='pessoa_fisica',
        primary_key=True
    )
    nome = models.CharField(max_length=255)
    documento_identificacao = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14)
    data_nascimento = models.DateField()
    estado_civil = models.CharField(max_length=50)
    profissao = models.CharField(max_length=100)
    nacionalidade = models.CharField(max_length=100)
    naturalidade = models.CharField(max_length=100)
    endereco = models.CharField(max_length=255)
    bairro = models.CharField(max_length=100)
    cidade_uf = models.CharField(max_length=100)
    cep = models.CharField(max_length=9)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()

    nome_conjuge = models.CharField(max_length=255, blank=True, null=True)
    cpf_conjuge = models.CharField(max_length=14, blank=True, null=True)
    profissao_conjuge = models.CharField(max_length=100, blank=True, null=True)
    nacionalidade_conjuge = models.CharField(max_length=100, blank=True, null=True)
    naturalidade_conjuge = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nome

class PessoaJuridica(models.Model):
    requerimento = models.OneToOneField(
        'Requerimento',
        on_delete=models.CASCADE,
        related_name='pessoa_juridica',
        primary_key=True
    )
    razao_social = models.CharField(max_length=255)
    cnpj = models.CharField(max_length=18)
    endereco_pj = models.CharField(max_length=255)
    nome_representante_legal = models.CharField(max_length=255)
    rg_representante_legal = models.CharField(max_length=100)
    cpf_representante_legal = models.CharField(max_length=14)
    endereco_representante_legal = models.CharField(max_length=255)
    bairro = models.CharField(max_length=100)
    cidade_uf = models.CharField(max_length=100)
    cep = models.CharField(max_length=9)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.razao_social

class Procurador(models.Model):
    requerimento = models.ForeignKey(
        'Requerimento',
        on_delete=models.CASCADE,
        related_name='procuradores'
    )
    nome = models.CharField(max_length=255)
    cpf = models.CharField(max_length=14)
    rg = models.CharField(max_length=100)
    expedidor = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nome

class Imovel(models.Model):
    requerimento = models.OneToOneField(
        'Requerimento',
        on_delete=models.CASCADE,
        related_name='imovel'
    )
    municipio = models.CharField(max_length=100)
    loteamento_bairro = models.CharField(max_length=100)
    quadra = models.CharField(max_length=50)
    lote = models.CharField(max_length=50)

    def __str__(self):
        return f"Imóvel em {self.municipio}, Lote: {self.lote}"

class DocumentoAnexado(models.Model):
    requerimento = models.ForeignKey(
        'Requerimento',
        on_delete=models.CASCADE,
        related_name='documentos_anexados'
    )
    tipo_documento = models.CharField(max_length=255)
    arquivo = models.FileField(upload_to='documentos_regularizacao/')

    def __str__(self):
        return f"Documento: {self.tipo_documento} para Requerimento #{self.requerimento.id}"
    