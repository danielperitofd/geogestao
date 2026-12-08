import json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache
from .models import Workspace

@login_required
@never_cache
def home(request):
    return render(request,'app.html')

@never_cache
@require_http_methods(['GET','PUT'])
def workspace_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error':'Autenticação necessária'},status=401)
    if request.method == 'GET':
        row = Workspace.objects.filter(owner=request.user).first()
        return JsonResponse(row.data if row else {})
    try:
        if len(request.body)>5*1024*1024:
            return JsonResponse({'error':'Arquivo grande demais'},status=413)
        data=json.loads(request.body,parse_constant=lambda _: (_ for _ in ()).throw(ValueError('nonfinite')))
        keys=['clients','contracts','budgets','teams','production','assets','fleet','materials','finance','prices']
        if not isinstance(data,dict) or data.get('schema')!=1 or not isinstance(data.get('draft'),dict) or any(not isinstance(data.get(k),list) or any(not isinstance(r,dict) for r in data[k]) for k in keys):
            raise ValueError('invalid schema')
    except (ValueError,TypeError,UnicodeDecodeError):
        return JsonResponse({'error':'Dados inválidos'},status=400)
    Workspace.objects.update_or_create(owner=request.user,defaults={'data':data})
    return JsonResponse({'saved':True})
