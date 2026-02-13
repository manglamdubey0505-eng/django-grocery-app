from django.shortcuts import render, redirect , get_object_or_404
from cart.models import Cart
from .models import Order, OrderItem
from django.contrib.auth.decorators import login_required




@login_required
def checkout(request):

    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.all()

    total = sum(item.total_price() for item in cart_items)

    if request.method == "POST":
        address = request.POST.get("address")

        # 1️⃣ Create Order
        order = Order.objects.create(
            user=request.user,
            address=address,
            total_amount=total,
            status='Pending'
        )

        # 2️⃣ Create Order Items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.discounted_price()
            )

        # 3️⃣ Clear Cart
        cart_items.delete()

        return redirect('home')

    context = {
        'cart_items': cart_items,
        'total': total
    }

    return render(request, 'checkout.html', context)

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'orders/order_history.html', {
        'orders': orders
    })


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    return render(request, 'orders/order_detail.html', {
        'order': order
    })
