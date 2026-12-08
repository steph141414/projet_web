from django.shortcuts import render
from post.models import tip

# Create your views here.
def index(request):
    tips=tip.objects.all()
    return render(request, 'tips/index.html', { 'tips': tips})