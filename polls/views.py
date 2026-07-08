from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Item
from .forms import ItemForm
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView

# Create your views here.
def index(request):
    # return(request, "home.html")
    # template = loader.get_template('polls/index.html')
    item_list = Item.objects.all()
    context = {
        'item_list' :  item_list,
    }
    return render(request , 'polls/index.html', context)

class IndexClassViews(ListView):
    model = Item;
    template_name = 'polls/index.html'
    context_object_name = 'item_list'

def item(request):
    return HttpResponse("This is Item")

def detail(request, item_id):
    item = Item.objects.get(pk=item_id)
    context = {
        'item' : item ,
    }
    return render(request,"polls/detail.html", context)


class PollsDetail(DetailView):
    model = Item
    template_name = 'polls/detail.html'
    
def create_item(request):
    form = ItemForm(request.POST or None)
    
    if form.is_valid():
        form.save()
        return redirect('polls:index')
    return render(request,'polls/item-form.html',{'form':form})

#  this is a class  based view for create item
class CreateItem(CreateView):
    model = Item
    fields = ['item_name','item_desc','item_price','item_image']
    template_name = 'polls/item-form.html'
    
    def form_valid(self, form):
        form.instance.user_name = self.request.user
        return super().form_valid(form)


def update_item(request,id):
    item = Item.objects.get(id=id)
    form = ItemForm(request.POST or None , instance = item)
    
    if form.is_valid():
        form.save()
        return redirect('polls:index')
    return render(request,'polls/item-form.html' , {'form':form, 'item':item})

def delete_item(request,id):
    item = Item.objects.get(id=id)
    if request.method == 'POST':
        item.delete()
        return redirect('polls:index')
    return render(request, 'polls/item-delete.html',{'item':item})
     