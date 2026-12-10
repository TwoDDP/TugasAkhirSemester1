from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Item, Profile, Comment
from .forms import ItemForm
from django.contrib.auth import logout

def item_list(request):
    items = Item.objects.all().order_by('-created_at')

    query = request.GET.get('q', '')
    category = request.GET.get('kategori', '').strip()

    if category:
        matching_category = Item.objects.filter(
            category__istartswith=category
        ).values_list('category', flat=True).first()

        if matching_category:
            category = matching_category

    if query:
        items = items.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    if category:
         items = items.filter(category__iexact=category.strip())
         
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
    user = request.user
    attributes = request.session.get('attributes', {})

    # Mapping nama lengkap dari SSO
    full_name = (attributes.get('nama') or '').strip()

    if full_name:
        name_parts = full_name.split(maxsplit=1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''

        if user.first_name != first_name or user.last_name != last_name:
            user.first_name = first_name
            user.last_name = last_name
            user.save(update_fields=['first_name', 'last_name'])
    
    # Mapping email UI dari username SSO
    if user.username and not user.email:
        user.email = f'{user.username}@ui.ac.id'
        user.save(update_fields=['email'])

    # Mapping kode organisasi ke nama fakultas
    ORG_MAPPING = {
        '01.00.12.01': 'Fakultas Ilmu Komputer',
    }

    user_profile, created = Profile.objects.get_or_create(
        user=user
    )

    update_fields = []

    # NPM
    npm = attributes.get('npm')
    if npm and not Profile.objects.exclude(
        pk=user_profile.pk
    ).filter(npm=npm).exists():
        if user_profile.npm != npm:
            user_profile.npm = npm
            update_fields.append('npm')

    # Role
    role = attributes.get('peran_user')
    if role and user_profile.role != role:
        user_profile.role = role
        update_fields.append('role')

    # Fakultas
    org_code = attributes.get('kd_org')
    fakultas = ORG_MAPPING.get(org_code)

    if fakultas and user_profile.fakultas != fakultas:
        user_profile.fakultas = fakultas
        update_fields.append('fakultas')

    if update_fields:
        user_profile.save(update_fields=update_fields)

    active_items = Item.objects.filter(
        reported_by=user,
        status='OPEN'
    ).order_by('-created_at')

    completed_items = Item.objects.filter(
        reported_by=user,
        status='RESOLVED'
    ).order_by('-created_at')

    return render(request, 'items/profile.html', {
        'user': user,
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