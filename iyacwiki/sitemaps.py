from datetime import datetime
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from medicine.models import DrugProductList

class StaticViewSitemap(Sitemap):
    def items(self):
        return ['index'] + list(DrugProductList.objects.filter(cancel_name="정상").values_list('item_seq', flat=True))

    def location(self, item):
        if item == 'index':
            return reverse('index')
        else:
            return f'/medicine/{item}/'

    def priority(self, item):
        if item == 'index':
            return 0.5
        else:
            return 1.0

    def changefreq(self, item):
        if item == 'index':
            return 'monthly'
        else:
            return 'weekly'
    def lastmod(self, item):
        return datetime.today()
