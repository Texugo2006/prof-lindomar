from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .models import Usuario, Imovel, Contrato, Pagamento
from .serializers import (
    UsuarioSerializer, 
    ImovelSerializer,
    ContratoSerializer,
    PagamentoSerializer
)

class UsuarioListCreateAPIView(ListCreateAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer