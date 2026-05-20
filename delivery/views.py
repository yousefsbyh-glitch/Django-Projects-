from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Delivery
from .forms import DeliveryForm
from django.contrib.auth.mixins import LoginRequiredMixin

from django.http import JsonResponse

def delivery_api(request):

    data = list(Delivery.objects.values())

    return JsonResponse(data, safe=False)


# def delivery_list(request):
#     deliveries = Delivery.objects.all()
#     return render(request, 'delivery/delivery_list.html', {'deliveries': deliveries})

# def delivery_detail(request, pk):
#     delivery = get_object_or_404(Delivery, pk=pk)
#     return render(request, 'delivery/delivery_detail.html', {'delivery': delivery})

# def delivery_create(request):
#     if request.method == 'POST':
#         form = DeliveryForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('delivery_list')
#     else:
#         form = DeliveryForm()
#     return render(request, 'delivery/delivery_form.html', {'form': form})

# def delivery_update(request, pk):
#     delivery = get_object_or_404(Delivery, pk=pk)
#     if request.method == 'POST':
#         form = DeliveryForm(request.POST, instance=delivery)
#         if form.is_valid():
#             form.save()
#             return redirect('delivery_detail', pk=delivery.pk)
#     else:
#         form = DeliveryForm(instance=delivery)
#     return render(request, 'delivery/delivery_form.html', {'form': form})

# def delivery_delete(request, pk):
#     delivery = get_object_or_404(Delivery, pk=pk)
#     if request.method == 'POST':
#         delivery.delete()
#         return redirect('delivery_list')
#     return render(request, 'delivery/delivery_confirm_delete.html', {'delivery': delivery})



class DeliveryListView(LoginRequiredMixin, ListView):
    model = Delivery
    template_name = 'delivery/delivery_list.html'
    context_object_name = 'deliveries'


class DeliveryDetailView(LoginRequiredMixin, DetailView):
    model = Delivery
    template_name = 'delivery/delivery_detail.html'
    context_object_name = 'delivery'


class DeliveryCreateView(LoginRequiredMixin, CreateView):
    model = Delivery
    form_class = DeliveryForm
    template_name = 'delivery/delivery_form.html'
    success_url = reverse_lazy('delivery_list')


class DeliveryUpdateView(UpdateView):
    model = Delivery
    form_class = DeliveryForm
    template_name = 'delivery/delivery_form.html'

    def get_success_url(self):
        return reverse_lazy(
            'delivery_detail',
            kwargs={'pk': self.object.pk}
        )


class DeliveryDeleteView(DeleteView):
    model = Delivery
    template_name = 'delivery/delivery_confirm_delete.html'
    success_url = reverse_lazy('delivery_list')