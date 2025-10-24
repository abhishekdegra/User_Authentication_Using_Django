from django.shortcuts import render
from .models import Post
from django.utils import timezone
from django.shortcuts import render, get_object_or_404
from .forms import PostForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required # <-- Yeh import karna zaroori hai
from .forms import PostForm
# ... baaki ke imports

@login_required
def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            # Step 1: Post ko database mein save mat karo, sirf object banao
            post = form.save(commit=False)
            
            # Step 2: Currently jo user login hai, usse post ka author bana do
            post.author = request.user
            
            # Step 3: Ab post ko author ke saath database mein save karo
            post.save()
            
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})

def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_edit.html', {'form': form})

def post_delete(request, pk):
    post_to_delete = get_object_or_404(Post, pk=pk)
    post_to_delete.delete()
    # post_list aapke main blog page ke URL ka 'name' hai
    return redirect('post_list') 