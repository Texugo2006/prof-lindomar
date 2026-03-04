from django.db import models

class Usuario(models.Model): 
    TIPO_CHOICES = [
        ('LOCADOR', 'LOCADOR'),
        ('LOCATARIO', 'Locatario'),    
    ]
    name = models.CharField(max_length=100)
    email = models.EmailField()
    telephone = models.CharField(max_length=20, null=True, blank=True)
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES)
    
    def __str__(self):
        return self.name

class Imovel(models.Model):
    STATUS_CHOICES = [
        ('DISPONIVEL', 'Disponível'),
        ('ALUGADO', 'Alugado'),
 ]
    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=100)
    valor_aluguel = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    locador = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='imoveis_locador')
     
    def __str__(self):
            return self.titulo
        
class Contrato(models.Model):
        data_inicio = models.DateField()
        data_fim = models.DateField()
        valor = models.DecimalField(max_digits=10, decimal_places=2)
        Imovel = models.ForeignKey('Imovel', on_delete=models.CASCADE, related_name='contratos')
        locatario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='locatarios')
        locador = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='locadores')
        def __str__(self):
            return f"Contrato {self.id}"
class Pagamento(models.Model):
        data_pagamento = models.DateField()
        valor = models.DecimalField(max_digits=10, decimal_places=2)
        contrato = models.ForeignKey('Contrato', on_delete=models.CASCADE, related_name='pagamentos')
        
        def __str__(self):
            return f"Pagamento {self.id} - Contrato {self.contrato.id}"