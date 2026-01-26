from django.views.generic import ListView, CreateView, DetailView 
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Topic, Message, ForumCategory
from django.shortcuts import get_object_or_404
from .forms import TopicForm, MessageForm

class CategoryListView(ListView):
    model = ForumCategory
    template_name = 'forum/category_list.html'
    context_object_name = 'categories'

class TopicListView(ListView):
    model = Topic
    template_name = 'forum/topic_list.html'
    context_object_name = 'topics'
    paginate_by = 20
    
    def get_queryset(self):
        category_id = self.kwargs.get('category_id')
        if category_id:
            return Topic.objects.filter(category_id=category_id).order_by('-created_at')
        return Topic.objects.all().order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if 'category_id' in self.kwargs:
            context['category'] = ForumCategory.objects.get(pk=self.kwargs['category_id'])
        return context

class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    form_class = TopicForm
    template_name = 'forum/topic_form.html'
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('topic_detail', kwargs={'pk': self.object.pk})

class TopicDetailView(DetailView):
    model = Topic
    template_name = 'forum/topic_detail.html'
    context_object_name = 'topic'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['message_form'] = MessageForm()
        return context

class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'forum/message_form.html'
    
    def form_valid(self, form):
        topic = get_object_or_404(Topic, pk=self.kwargs['topic_id'])
        form.instance.topic = topic
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('topic_detail', kwargs={'pk': self.kwargs['topic_id']})