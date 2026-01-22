from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin 
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Announcement
from .forms import AnnouncementForm


class  AnnouncementListView(ListView):
    model = Announcement
    template_name = 'announcement/announcement_list'
    context_object_name = ' announcements'
    paginate_by = 10
    
class AnnouncementCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'announcements/announcement_form.html'
    success_url = reverse_lazy('announcement_list')
    
    def test_func(self):
        return self.request.user.is_moderator()
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Оголошення успішно створено!')
        return super().form_valid(form)

class AnnouncementDetailView(DetailView):
    model = Announcement
    template_name = 'announcements/announcement_detail.html'
    context_object_name = 'announcement'
