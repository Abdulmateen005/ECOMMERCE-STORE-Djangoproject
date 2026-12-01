from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from orders.models import Order
from django.db import transaction

@login_required
def payment_page(request):
    order_id = request.session.get('current_order_id')
    if not order_id:
        return redirect('cart_detail')  # adjust route

    order = get_object_or_404(Order, id=order_id, user=request.user)

    if request.method == 'POST':
        method = request.POST.get('payment_method')
        order.payment_method = method

        if method == 'COD':
            order.payment_status = 'PROCESSING'
            order.payment_transaction_id = ''
            order.save()
            del request.session['current_order_id']
            return redirect('order_success', order_id=order.id)

        elif method in ['JAZZ', 'EASY']:
            tx_id = request.POST.get('transaction_id', '').strip()
            if not tx_id:
                return render(request, 'payment/payment.html', {
                    "order": order, 
                    "error": "Transaction ID required."
                })

            with transaction.atomic():
                order.payment_transaction_id = tx_id
                order.payment_status = 'PAID'
                order.save()
                del request.session['current_order_id']
                return redirect('order_success', order_id=order.id)

        elif method == 'CARD':
            with transaction.atomic():
                order.payment_status = 'PAID'
                order.payment_transaction_id = request.POST.get('card_tx_id','CARDMOCK123')
                order.save()
                del request.session['current_order_id']
                return redirect('order_success', order_id=order.id)

    return render(request, 'payment/payment.html', {"order": order})
