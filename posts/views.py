
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Comment

def post_list(request):
    posts = Post.objects.filter(is_pinned=False).order_by('-created_at')
    pinned_posts = Post.objects.filter(is_pinned=True)
    return render(request, 'posts.html', {
        'posts': posts,
        'pinned_posts': pinned_posts
    })

@login_required
def create_post(request):
    if request.method == 'POST':
        # Логика создания поста
        pass
    return render(request, 'posts/create.html')


from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views import View
from .models import Post, Comment
from .forms import PostForm, CommentForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, DeleteView, UpdateView


class PostListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'
    paginate_by = 20

    
    def get_queryset(self):
        queryset = Post.objects.filter(is_pinned=False).order_by('-created_at')
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pinned_posts'] = Post.objects.filter(is_pinned=True)
        return context

class PostCreateView(LoginRequiredMixin, CreateView):


    def get_queryset(self):
        queryset = Post.objects.filter(is_pinned = False).order_by('-created_at')
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pinned_post'] = Post.objects.filter(is_pinned = True)
        return context
    
class PostCreateView(LoginRequiredMixin,CreateView):

    model = Post
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        response = super().form_valid(form)
        hashtags_text = form.cleaned_data.get('hashtags', '')
        if hashtags_text:
            from .models import Hashtag
            hashtag_names = [name.strip().lower() for name in hashtags_text.split(',') if name.strip()]
            for name in hashtag_names():
                hashtag,created = Hashtag.objects.get_or_create(name = name)
                self.object.hashtags.add(hashtag)
        messages.success(self.request, 'Пост успішно створено!')
        return response 
    
class PostDetailView(DetailView):
    model = Post 
    template_name = 'posts/post_detail.html'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['comments'] = self.object.comment.all()
        return context
    
class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_form'

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author or self.request.user.is_moderator()

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs = {'pk': self.object.pk})
    
class PostDeleteview(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Post
    template_name = 'posts/post_confirm_delete.html'
    success_url = reverse_lazy('post_list')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author or self.request.user.is_moderator()


class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'posts/add_comment.html'
    
    def form_valid(self, form):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        form.instance.post = post
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.kwargs['pk']})

class LikePostView(LoginRequiredMixin, View):
    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
class CommentCreateView(LoginRequiredMixin,CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'posts/add_comment.html'

    def form_valid(self, form): 
        post = get_object_or_404(Post, pk = self.kwargs['pk'])
        form.instance.post = post
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('post_detail',  pk = self.kwargs['pk'])
    
class LikePostView(LoginRequiredMixin,View):
    def post(self,request,pk):
        post = get_object_or_404(Post, pk = pk)

        if request.user in post.likes.all():
            post.likes.remove(request.user)
        else:
            post.likes.add(request.user)
        return redirect('post_detail', pk = pk)

