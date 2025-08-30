# leads/filters.py
import django_filters
from .models import Lead

class LeadFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='Name')
    email = django_filters.CharFilter(lookup_expr='icontains', label='Email')
    company = django_filters.CharFilter(lookup_expr='icontains', label='Company')
    
    class Meta:
        model = Lead
        fields = ['name', 'email', 'company', 'status', 'source', 'assigned_to']