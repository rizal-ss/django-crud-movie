from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.urls import reverse 
from .models import Movie
from .forms import MovieForm

# Daftar Film
def movie_list(request):
    movies = Movie.objects.all().order_by('id')
    paginator = Paginator(movies, 5)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'movies/list.html', {'page_obj': page_obj})

# Detail Film
def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    return render(request, 'movies/detail.html', {'movie': movie})

# Tambah Film
def add_movie(request):
    page = request.GET.get('page', '1')
    if request.method == "POST":
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(f"{reverse('movie_list')}?page={page}") 
    else:
        form = MovieForm()
    return render(request, 'movies/add.html', {'form': form})

# Edit Film
def edit_movie(request, id):
    movie = get_object_or_404(Movie, id=id)
    page = request.GET.get('page', '1') 
    if request.method == "POST":
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect(f"{reverse('movie_list')}?page={page}") 
    else:
        form = MovieForm(instance=movie)
    return render(request, 'movies/edit.html', {'form': form})

# Hapus Film
def delete_movie(request, id):
    movie = get_object_or_404(Movie, id=id)
    page = request.GET.get('page', '1') 
    movie.delete()
    return redirect(f"{reverse('movie_list')}?page={page}")

