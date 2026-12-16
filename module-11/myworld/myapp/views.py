#Mariana Baker
#11.2 Assignment

from django.http import HttpResponse


def index(request):
    return HttpResponse("Baker says Hello!")
