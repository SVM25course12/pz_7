from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Movie, UserMovieData
from .forms import UserMovieDataForm

def home(request):
    categories = Movie.CATEGORY_CHOICES
    movies_by_category = {}
    for cat, _ in categories:
        movies = Movie.objects.filter(category=cat)[:5]
        if movies:
            movies_by_category[cat] = movies
    return render(request, 'movies/home.html', {'movies_by_category': movies_by_category})

def movie_list(request):
    movies = Movie.objects.all()
    query = request.GET.get('q')
    category = request.GET.get('category')
    year = request.GET.get('year')
    actor = request.GET.get('actor')
    director = request.GET.get('director')

    if query:
        movies = movies.filter(Q(title__icontains=query))
    if category:
        movies = movies.filter(category=category)
    if year and year.isdigit():
        movies = movies.filter(year=year)
    if actor:
        movies = movies.filter(cast__icontains=actor)
    if director:
        movies = movies.filter(director__icontains=director)

    return render(request, 'movies/movie_list.html', {
        'movies': movies,
        'categories': Movie.CATEGORY_CHOICES,
        'query': query,
        'selected_category': category,
        'selected_year': year,
        'selected_actor': actor,
        'selected_director': director,
    })

@login_required
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    user_data, created = UserMovieData.objects.get_or_create(user=request.user, movie=movie)

    if request.method == 'POST':
        form = UserMovieDataForm(request.POST, instance=user_data)
        if form.is_valid():
            form.save()
            return redirect('movies:movie_detail', pk=pk)
    else:
        form = UserMovieDataForm(instance=user_data)

    return render(request, 'movies/movie_detail.html', {
        'movie': movie,
        'form': form,
    })

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('movies:home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})