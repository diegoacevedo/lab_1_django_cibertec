from django.shortcuts import render, redirect
from . models import Review
from . forms import ReviewForm

# Create your views here.

# index page | landing page | página de inicio


# INDEX PAGE

def index(request):
    return render(request,'index.html')

# LISTAR RESEÑAS (LIST REVIEWS)

def list_review(request):
    reviews = Review.objects.all()
    params = {'reviews':reviews}
    return render(request, 'list_review.html', params)

# AÑADIR RESEÑAS (ADD REVIEWS)

def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        form.save()
        return redirect(add_review)
    else:
        form = ReviewForm()
        params = {'form':form}

    return render(request,'add_review.html',params)