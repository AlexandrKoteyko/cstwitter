from django.views.generic import TemplateView
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ContactForm

class HomeView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
       ##################################################  # Додайте сюди будь-які додаткові дані для головної сторін
        return context

class AboutView(TemplateView):
    template_name = 'core/about.html'

class RulesView(TemplateView):
    template_name = 'core/rules.html'

class ContactView(FormView):
    template_name = 'core/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('core:contact_success')
    
    def form_valid(self, form):
        form.send_email()
        return super().form_valid(form)

class ContactSuccessView(TemplateView):
    template_name = 'core/contact_success.html'

class HelpView(TemplateView):
    template_name = 'core/help.html'

class FAQView(TemplateView):
    template_name = 'core/faq.html'

class StatsView(LoginRequiredMixin, TemplateView):
    template_name = 'core/stats.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        #   Додайте сюди логіку для збору статистики сайту
        return context

class GlobalSearchView(TemplateView):
    template_name = 'core/search.html'

class StatusView(TemplateView):
    template_name = 'core/status.html'

class SitemapView(TemplateView):
    template_name = 'core/sitemap.html'

class APIInfoView(TemplateView):
    template_name = 'core/api_info.html'

class SupportView(TemplateView):
    template_name = 'core/support.html'

class Custom404View(TemplateView):
    template_name = 'core/404.html'

class Custom500View(TemplateView):
    template_name = 'core/500.html'