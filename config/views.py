from django.shortcuts import render , HttpResponse

def home(request):
    # return HttpResponse('hi boy.')
    return render(request , "home.html")


def about(request):
    # return HttpResponse('I am boy.')
    return render(request , "about.html")