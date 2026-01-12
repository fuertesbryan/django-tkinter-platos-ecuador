from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import PlatoTipico

def lista_platos(request):
    platos = PlatoTipico.objects.all()
    
    # Filtros opcionales
    region = request.GET.get('region')
    if region:
        platos = platos.filter(region=region)
    
    vegetariano = request.GET.get('vegetariano')
    if vegetariano == 'si':
        platos = platos.filter(es_vegetariano=True)
    
    context = {
        'platos': platos,
        'total_platos': platos.count(),
        'regiones': PlatoTipico.REGIONES,
    }
    
    return render(request, 'platos/lista_platos.html', context)

def detalle_plato(request, pk):
    """
    Vista basada en función para mostrar detalles de un plato
    """
    plato = get_object_or_404(PlatoTipico, pk=pk)
    
    context = {
        'plato': plato,
    }
    
    return render(request, 'platos/detalle_plato.html', context)

class ListaPlatosView(ListView):
    """
    Vista basada en clase para listar platos
    """
    model = PlatoTipico
    template_name = 'platos/lista_platos.html'
    context_object_name = 'platos'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        region = self.request.GET.get('region')
        if region:
            queryset = queryset.filter(region=region)
        return queryset

class DetallePlatoView(DetailView):
    """
    Vista basada en clase para detalle de plato
    """
    model = PlatoTipico
    template_name = 'platos/detalle_plato.html'
    context_object_name = 'plato'