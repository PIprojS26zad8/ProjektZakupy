from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Product, ProductSignup, Comment, Vote


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('shopping_list')
    else:
        form = UserCreationForm()

    return render(request, 'shopping_list/index.html', {'form': form, 'action': 'register'})


@login_required
def profile_view(request):
    user = request.user
    context = {
        'username': user.username,
        'date_joined': user.date_joined,
        'email': user.email,
        'action': 'profile'
    }
    return render(request, 'shopping_list/index.html', context)


@login_required
def shopping_list_view(request):
    if request.method == 'POST':
        product_name = request.POST.get('name', '').strip()
        if product_name:
            Product.objects.create(name=product_name, is_bought=False, user=request.user)
        return redirect('shopping_list')

    products_to_buy = Product.objects.filter(is_bought=False)
    products_bought = Product.objects.filter(is_bought=True)

    user_signed_up_ids = set(
        ProductSignup.objects.filter(user=request.user).values_list('product_id', flat=True)
    )
    user_voted_ids = set(
        Vote.objects.filter(user=request.user).values_list('product_id', flat=True)
    )

    context = {
        'to_buy': products_to_buy,
        'bought': products_bought,
        'count_remaining': products_to_buy.count(),
        'user_signed_up_ids': user_signed_up_ids,
        'user_voted_ids': user_voted_ids,
        'action': 'list'
    }
    return render(request, 'shopping_list/index.html', context)


@login_required
def product_buy(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=id)
        product.is_bought = True
        product.save()
    return redirect('shopping_list')


@login_required
def product_delete(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=id, user=request.user)
        product.delete()
    return redirect('shopping_list')


@login_required
def product_signup(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=id)
        ProductSignup.objects.get_or_create(product=product, user=request.user)
    return redirect('shopping_list')


@login_required
def product_resign(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=id)
        ProductSignup.objects.filter(product=product, user=request.user).delete()
    return redirect('shopping_list')


@login_required
def product_vote(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=id)
        Vote.objects.get_or_create(product=product, user=request.user)
    return redirect('shopping_list')


@login_required
def add_comment(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=id)
        content = request.POST.get('content', '').strip()
        if content:
            Comment.objects.create(product=product, user=request.user, content=content)
    return redirect('shopping_list')