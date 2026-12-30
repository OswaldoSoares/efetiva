from clientes.models import Cliente
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from minutas.models import Minuta
from pessoas.models import Pessoal
from veiculos.models import Veiculo


class NotasClientes(models.Model):
    idNotasClientes = models.AutoField(primary_key=True)
    Emitente = models.CharField(max_length=200, blank=True, null=True)
    Endereco_emi = models.CharField(max_length=200, blank=True, null=True)
    CEP_emi = models.CharField(max_length=8, blank=True, null=True)
    Bairro_emi = models.CharField(max_length=100, blank=True, null=True)
    Cidade_emi = models.CharField(max_length=30, default="SÃO PAULO")
    Estado_emi = models.CharField(max_length=2, default="SP")
    DataColeta = models.DateField(default=0)
    LocalColeta = models.CharField(max_length=200)
    NumeroNota = models.CharField(max_length=15, default=0)
    SerieNota = models.CharField(max_length=5, blank=True, null=True)
    CNPJ = models.CharField(max_length=18, blank=True, null=True)
    Destinatario = models.CharField(max_length=200, blank=True, null=True)
    Endereco = models.CharField(max_length=200, blank=True, null=True)
    CEP = models.CharField(max_length=8, blank=True, null=True)
    Bairro = models.CharField(max_length=100, blank=True, null=True)
    Cidade = models.CharField(max_length=30, default="SÃO PAULO")
    Estado = models.CharField(max_length=2, default="SP")
    Contato = models.CharField(max_length=150, blank=True, null=True)
    Informa = models.CharField(max_length=500, blank=True, null=True)
    Volume = models.IntegerField(default=0)
    Peso = models.DecimalField(max_digits=9, decimal_places=3, default=0)
    Valor = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    StatusNota = models.CharField(max_length=25)
    Historico = models.TextField(default="", blank=True, null=True)
    idCliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    class Meta:
        db_table = "notas_cliente"

    def __str__(self):
        return str(self.idNotasClientes)

    def save(self, *args, **kwargs):
        self.LocalColeta = self.LocalColeta.upper()
        self.NumeroNota = self.NumeroNota.upper()
        self.Destinatario = self.Destinatario.upper()
        self.Endereco = self.Endereco.upper()
        self.Bairro = self.Bairro.upper()
        self.Cidade = self.Cidade.upper()
        self.Estado = self.Estado.upper()
        self.Contato = self.Contato.upper()
        self.Informa = self.Informa.upper()
        self.StatusNota = self.StatusNota.upper()
        self.Historico = self.Historico.upper()

        super(NotasClientes, self).save(*args, **kwargs)

    objects = models.Manager()


class NotasOcorrencias(models.Model):
    idNotasOcorrencia = models.AutoField(primary_key=True)
    DataOcorrencia = models.DateField(default=0)
    TipoOcorrencia = models.CharField(max_length=25, default="PENDENTE")
    Ocorrencia = models.TextField(default="", blank=True, null=True)
    DataAgendada = models.DateField(default=0)
    idNotasClientes = models.ForeignKey(
        NotasClientes, on_delete=models.CASCADE
    )

    class Meta:
        db_table = "notas_ocorrencia"

    def __str__(self):
        return str(self.idNotasOcorrencia)

    def save(self, *args, **kwargs):
        self.Ocorrencia = self.Ocorrencia.upper()

        super(NotasOcorrencias, self).save(*args, **kwargs)

    objects = models.Manager()


class Romaneios(models.Model):
    idRomaneio = models.AutoField(primary_key=True)
    Romaneio = models.IntegerField()
    DataRomaneio = models.DateField(default=0)
    Fechado = models.BooleanField(default=False)
    idMotorista = models.ForeignKey(
        Pessoal, on_delete=models.PROTECT, blank=True, null=True
    )
    idVeiculo = models.ForeignKey(
        Veiculo, on_delete=models.PROTECT, blank=True, null=True
    )
    idMinuta = models.ForeignKey(
        Minuta, on_delete=models.PROTECT, blank=True, null=True
    )
    idCliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)

    class Meta:
        db_table = "romaneios"

    def __str__(self):
        return str(self.idRomaneio)

    objects = models.Manager()


class RomaneioNotas(models.Model):
    idRomaneioNotas = models.AutoField(primary_key=True)
    idRomaneio = models.ForeignKey(Romaneios, on_delete=models.CASCADE)
    idNotasClientes = models.ForeignKey(
        NotasClientes, on_delete=models.CASCADE
    )

    class Meta:
        db_table = "romaneio_notas"

    def __str__(self):
        return str(self.idRomaneioNotas)

    objects = models.Manager()


class GrupoTelegram(models.Model):
    idGrupoTelegram = models.AutoField(primary_key=True)
    Nome = models.CharField("nome do grupo", max_length=60)
    ChatId = models.CharField(
        "código do grupo",
        max_length=32,
        validators=[RegexValidator(r"^-\d+$", "Use o formato -123456789.")],
    )
    idCliente = models.OneToOneField(
        Cliente,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        verbose_name="cliente",
        help_text="Em branco: grupo padrão, usado por clientes sem grupo.",
    )

    class Meta:
        db_table = "grupo_telegram"
        ordering = ["Nome"]
        verbose_name = "grupo do Telegram"
        verbose_name_plural = "grupos do Telegram"

    def __str__(self):
        return self.Nome

    def clean(self):
        padrao = GrupoTelegram.objects.filter(idCliente__isnull=True)
        if self.idCliente_id is None and padrao.exclude(pk=self.pk).exists():
            raise ValidationError("Já existe um grupo padrão cadastrado.")

    objects = models.Manager()
