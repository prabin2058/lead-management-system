# leads/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django_filters.views import FilterView
from django.shortcuts import render, redirect
from django.db.models import Count
from .models import Lead
from .forms import LeadForm
from .filters import LeadFilter



class LeadListView(LoginRequiredMixin, FilterView):
    model = Lead
    filterset_class = LeadFilter
    template_name = 'leads/list.html'
    context_object_name = 'leads'
    paginate_by = 10
    login_url = '/accounts/login/'  # Add this line
    
    def get_queryset(self):
        return Lead.objects.all().order_by('-created_at')

class LeadCreateView(LoginRequiredMixin, CreateView):
    model = Lead
    form_class = LeadForm
    template_name = 'leads/form.html'
    success_url = reverse_lazy('leads:list')
    login_url = '/accounts/login/'  # Add this line
    
    def form_valid(self, form):
        # You can add custom logic here before saving
        return super().form_valid(form)

class LeadUpdateView(LoginRequiredMixin, UpdateView):
    model = Lead
    form_class = LeadForm
    template_name = 'leads/form.html'
    context_object_name = 'lead'
    login_url = '/accounts/login/'  # Add this line
    
    def get_success_url(self):
        return reverse_lazy('leads:detail', kwargs={'pk': self.object.pk})

class LeadDetailView(LoginRequiredMixin, DetailView):
    model = Lead
    template_name = 'leads/detail.html'
    context_object_name = 'lead'
    login_url = '/accounts/login/'  # Add this line

# Dashboard view
def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('/accounts/login/?next=/leads/dashboard/')
    
    total_leads = Lead.objects.count()
    status_counts = Lead.objects.values('status').annotate(count=Count('status'))
    
    context = {
        'total_leads': total_leads,
        'status_counts': status_counts,
    }
    return render(request, 'leads/dashboard.html', context)