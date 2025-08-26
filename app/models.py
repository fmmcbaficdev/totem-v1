from django.db import models
from django.contrib.auth.models import User

# Opções para o status do requerimento
STATUS_CHOICES = [
    ('PENDENTE', 'Pendente'),
    ('EM_ANALISE', 'Em Análise'),
    ('CONCLUIDO', 'Concluído'),
    ('REJEITADO', 'Rejeitado'),
]

class Orgao(models.Model):
    """
    Modelo para representar os órgãos públicos que oferecem os serviços.
    """
    nome = models.CharField(max_length=200, unique=True)
    sigla = models.CharField(max_length=50, blank=True, null=True)
    site = models.URLField(max_length=200, blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome
    

class Servico(models.Model):
    """
    Modelo que representa um tipo de serviço.
    O campo de informações detalhadas será adicionado
    automaticamente pelo OneToOneField em InformacoesServico.
    """
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField()
    categoria = models.CharField(max_length=50)
    orgao = models.ForeignKey(
        'Orgao',
        on_delete=models.CASCADE,
        related_name='servicos'
    )
    def __str__(self):
        return self.nome

class InformacoesServico(models.Model):
    """
    Modelo para armazenar as informações detalhadas de um serviço,
    com um link para o modelo Servico.
    """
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


class Requerimento(models.Model):
    """
    Modelo central que representa uma solicitação de serviço.
    Cada requerimento está associado a um usuário e a um serviço.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requerimentos')
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE, related_name='requerimentos')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDENTE')
    data_solicitacao = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Requerimento #{self.id} para {self.servico.nome}"

class PessoaFisica(models.Model):
    """
    Modelo para dados do Requerente - Pessoa Física.
    """
    requerimento = models.ForeignKey(
        Requerimento,
        on_delete=models.CASCADE,
        related_name='pessoas_fisicas'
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
    """
    Modelo para dados do Requerente - Pessoa Jurídica.
    """
    requerimento = models.ForeignKey(
        Requerimento,
        on_delete=models.CASCADE,
        related_name='pessoas_juridicas'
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
    """
    Modelo para dados do Requerente - Procurador.
    """
    requerimento = models.ForeignKey(
        Requerimento,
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
    """
    Modelo para dados do Imóvel.
    """
    requerimento = models.OneToOneField(Requerimento, on_delete=models.CASCADE, related_name='imovel')
    municipio = models.CharField(max_length=100)
    loteamento_bairro = models.CharField(max_length=100)
    quadra = models.CharField(max_length=50)
    lote = models.CharField(max_length=50)

    def __str__(self):
        return f"Imóvel em {self.municipio}, Lote: {self.lote}"

class DocumentoAnexado(models.Model):
    """
    Modelo para anexos de documentos.
    """
    requerimento = models.ForeignKey(Requerimento, on_delete=models.CASCADE, related_name='documentos')
    tipo_documento = models.CharField(max_length=255)
    arquivo = models.FileField(upload_to='documentos_regularizacao/')

    def __str__(self):
        return f"Documento: {self.tipo_documento} para Requerimento #{self.requerimento.id}"
