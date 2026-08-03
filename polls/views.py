from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView

from .forms import ItemForm
from .models import Item


class IndexClassViews(ListView):
    model = Item
    template_name = 'polls/index.html'
    context_object_name = 'item_list'


def item(request):
    return HttpResponse("This is Item")


class PollsDetail(DetailView):
    model = Item
    template_name = 'polls/detail.html'


class CreateItem(LoginRequiredMixin, CreateView):
    model = Item
    fields = ['item_name', 'item_desc', 'item_price', 'item_image']
    template_name = 'polls/item-form.html'
    success_url = reverse_lazy('polls:index')


    def form_valid(self, form):
        form.instance.user_name = self.request.user
        return super().form_valid(form)



@login_required
def update_item(request, id):
    item = get_object_or_404(Item, id=id)
    if item.user_name != request.user:
        return redirect('polls:index')

    form = ItemForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect('polls:index')
    return render(request, 'polls/item-form.html', {'form': form, 'item': item})


@login_required
def delete_item(request, id):
    item = get_object_or_404(Item, id=id)
    if item.user_name != request.user:
        return redirect('polls:index')

    if request.method == 'POST':
        item.delete()
        return redirect('polls:index')
    return render(request, 'polls/item-delete.html', {'item': item})
