from django.http import HttpResponse

def home(request):
    # Ye code browser mein ek alert pop-up dikhayega
    return HttpResponse("<script>alert('Hello World! Meri website live ho gayi.'); window.location.href='/admin';</script>")