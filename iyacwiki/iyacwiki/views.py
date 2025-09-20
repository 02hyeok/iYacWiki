from django.views.generic import TemplateView
from medicine.forms import SearchForm
from django.conf import settings

class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = SearchForm()
        context['debug'] = settings.DEBUG
        context['page_type'] = 'home'
        return context
