from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Item, Profile, Comment
from .forms import ItemForm
from django.contrib.auth import logout

def item_list(request):
    items = Item.objects.all().order_by('-created_at')

    query = request.GET.get('q', '')
    category = request.GET.get('category', '')

    if query:
        items = items.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    if category:
        items = items.filter(category=category)

    categories = Item.objects.values_list(
        'category', flat=True
    ).distinct()

    return render(request, 'items/index.html', {
        'items': items,
        'query': query,
        'selected_category': category,
        'categories': categories,
    })


def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, 'items/detail.html', {'item': item})


def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            if request.user.is_authenticated:
                item.reported_by = request.user
            item.save()
            return redirect('terima_kasih')
    else:
        form = ItemForm()

    return render(request, 'items/form.html', {'form': form})

def terima_kasih(request):
    return render(request, 'items/terima_kasih.html')
    
def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk)

    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('item_detail', pk=item.pk)
    else:
        form = ItemForm(instance=item)

    return render(request, 'items/form.html', {
    'form': form,
    'item': item
    })


def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)

    if request.method == 'POST':
        item.delete()
        return redirect('item_list')

    return render(request, 'items/item_confirm_delete.html', {'item': item})


def item_resolve(request, pk):
    item = get_object_or_404(Item, pk=pk)

    if request.method == 'POST':
        item.status = 'RESOLVED'
        item.save()

    return redirect('item_detail', pk=item.pk)

@login_required
def profile(request):
    user_profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    active_items = Item.objects.filter(
        reported_by=request.user,
        status='OPEN'
    ).order_by('-created_at')

    completed_items = Item.objects.filter(
        reported_by=request.user,
        status='RESOLVED'
    ).order_by('-created_at')

    return render(request, 'items/profile.html', {
        'user': request.user,
        'profile': user_profile,
        'active_items': active_items,
        'completed_items': completed_items,
    })

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('index')

    return redirect('index')

@login_required
def tambah_komentar(request, pk):
    item = get_object_or_404(Item, pk=pk)

    if request.method == 'POST':
        isi = request.POST.get('isi', '').strip()

        if isi:
            Comment.objects.create(
                item=item,
                author=request.user,
                content=isi
            )

    return redirect('item_detail', pk=item.pk)