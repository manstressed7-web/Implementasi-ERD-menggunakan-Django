from django.shortcuts import render


def index(request):
    return render(request, 'index.html')


def pesanan(request, nama):
    context = {
        'nama': nama.title()
    }
    return render(request, 'pesanan.html', context)


def restoran(request, nama):
    context = {
        'nama': nama.title()
    }
    return render(request, 'restoran.html', context)


def menu(request, nama_menu):
    context = {
        'menu': nama_menu.title()
    }
    return render(request, 'menu.html', context)