from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, World!")

def outra(request):
    return HttpResponse("Outra página")