from django.shortcuts import render

def coupon_engine(request):
    """Coupon application interface."""
    context = {'title': 'Coupon Engine'}
    return render(request, 'chatbot/coupon.html', context)
