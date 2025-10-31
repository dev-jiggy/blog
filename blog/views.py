from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from .forms import PostForm, UserRegistrationForm, LoginForm
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    return HttpResponse("Welcome to the blog")
def about(request):
    return HttpResponse("This is the About Page")
def contact(request):
    return HttpResponse("Welcome to the Contact Page")

@login_required
def post_list(request):
    posts=Post.objects.all()
    return render(request, 'blog/post_list.html', {'posts': posts})

@login_required
def create_post(request):
    if request.method =='POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
        return render(request, 'blog/create_post.html', {'form' : form})

def details(request, pk):
     post = get_object_or_404(Post, pk=pk)
     return render(request, "blog/details.html", {'post': post})

def signup(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('post_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'blog/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            remember_me = form.cleaned_data.get('remember_me', False)
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                if not remember_me:
                    request.session.set_expiry(0)
                return redirect('post_list')
            else:
                return render(request, 'blog/login.html', {
                    'form': form,
                    'error':'Invalid username or password'
                })
        else:
            return render(request, 'blog/login.html',{
                'form': form,
                'error': 'Invalid login form'
            })        
    return render(request, 'blog/login.html', {'form': LoginForm()})

def edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method =='POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('details', pk=post.pk)
    else:
        form = PostForm()
        return render(request, 'blog/edit.html', {'form': form, 'post': post})

@login_required
def delete(request,pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')
    return render(request, 'blog/delete.html', {'post': post})        

def logout_view(request):
    logout(request)
    return redirect('home')