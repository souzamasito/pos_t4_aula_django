from rest_framework import filters, viewsets
from api.models import Empresa
from api.serializer import EmpresaSerializer, SomaSerializer

from rest_framework.decorators import api_view
from rest_framework.response import Response


from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from django_filters.rest_framework import DjangoFilterBackend

class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = Empresa.objects.all().order_by("id")
    serializer_class = EmpresaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["nome", "telefone"]        #filtro exato
    search_fields = ["nome", "telefone"]           #busca por texto 
    ordering_fields = ["id", "nome", "telefone"]   # ordenação permitida
    ordering = ["id"]                              # ordem padrão 
    
@api_view(["GET"])
def soma_view(request, numero1, numero2):
    total = numero1 + numero2
    return Response({"resultado": total})

@api_view(["POST"])
def soma_formato2(request):
    numero1 = request.data.get("numero1")
    numero2 = request.data.get("numero2")
    total = numero1 + numero2
    return Response({"resultado":total})

class SomaView(APIView):
    @swagger_auto_schema(request_body=SomaSerializer)
    def post(self, request):
        serializer = SomaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        dados = serializer.validated_data
        total = dados["numero1"] + dados["numero2"]
        return Response({"resultado": total})
    