from django.http import HttpResponseNotFound
from django.shortcuts import redirect, render
from django.utils.dateparse import parse_date

from .models import Item

def lost_item(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        category = request.POST.get('category', '')
        location = request.POST.get('location', '')
        description = request.POST.get('description', '')
        date = parse_date(request.POST.get('date', ''))
        item = Item.objects.create(name=name,category=category,location=location,description=description,date=date,)
        return redirect('find-item', item_id=item.pk)
    return render(request, 'lost.html')


def find_item(request, item_id):
    item = Item.objects.filter(id=item_id).first()
    if item is None:
        return HttpResponseNotFound('Item not found.')
    return render(request, 'found.html', {'item': item})


        