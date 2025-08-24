import django_filters

from .models import NetworkNode


class NetworkNodeFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(field_name="contact__country", lookup_expr="iexact")
    city = django_filters.CharFilter(field_name="contact__city", lookup_expr="iexact")

    class Meta:
        model = NetworkNode
        fields = ["node_type", "contact__country", "contact__city"]
