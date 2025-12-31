from django.http import HttpResponse,JsonResponse

def index(request):
    lst={'name':'ram',
         'age':22
         }
    return JsonResponse(lst)