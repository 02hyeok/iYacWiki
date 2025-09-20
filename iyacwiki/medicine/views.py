from django.views.generic import DetailView, ListView
from .models import DrugProductDetail, DrugProductList, EasyDrugInfo, SummaryDrugInfo
from .forms import SearchForm
from django.shortcuts import redirect
import xmltodict
from bs4 import BeautifulSoup
import re
import datetime
import json
import os

def split_sentences(text):
    sentences = re.split(r'(?<=다|오)\.', text)
    return [sentence.strip() + '.' for sentence in sentences if sentence.strip()]

def random_medicine_redirect(request):
    medicine = DrugProductList.objects.order_by('?').first()
    return redirect('medicine_detail', pk=medicine.pk)


class DrugProductListView(ListView):
    model = DrugProductList
    template_name = 'search_results.html'
    context_object_name = 'results'

    def get_queryset(self):
        form = SearchForm(self.request.GET or None)
        if form.is_valid():
            query = form.cleaned_data.get('query')
            if query:
                return DrugProductList.objects.filter(item_name__icontains=query)
        return DrugProductList.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = SearchForm(self.request.GET or None)
        context['page_type'] = 'search'
        context['current_year'] = datetime.datetime.now().year
        return context


class MedicineDetailView(DetailView):
    model = DrugProductList
    template_name = 'medicine_detail.html'
    context_object_name = 'medicine'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = SearchForm()
        
        item_seq = self.object.item_seq

        file_path = f"static/videos/{item_seq}.mp4"
        context['file_exists'] = os.path.exists(file_path)
        
        detail_info = DrugProductDetail.objects.filter(item_seq=item_seq).first()

        xml_fields = ['pn_doc_data', 'ee_doc_data', 'ud_doc_data', 'nb_doc_data']
        converted_data = {}
        for field in xml_fields:
            xml_data = getattr(detail_info, field)
            converted_data[field] = xml_to_html(xml_data)
        
        converted_data['insert_file'] = detail_info.insert_file
        converted_data['storage_method'] = detail_info.storage_method
        context['detail_info'] = converted_data
        
        if detail_info.cancel_date:
            cancel_date_str = str(int(detail_info.cancel_date))
            cancel_date_year = cancel_date_str[:4]
            cancel_date_month = cancel_date_str[4:6]
            cancel_date_day = cancel_date_str[6:8]
            context['cancel_date'] = f"{cancel_date_year}년 {cancel_date_month}월 {cancel_date_day}일"
        else:
            context['cancel_date'] = []
        
        summary_info = SummaryDrugInfo.objects.filter(item_seq=item_seq).first()
        if summary_info:
            summary_info_fields = ['ud_all', 'ud_old', 'ud_pregnant', 'ud_young', 'ud_disease', 'nb_all', 'nb_old', 'nb_pregnant', 'nb_young', 'nb_disease']
            converted_data = {}
            for field in summary_info_fields:
                summary_info_value = getattr(summary_info, field, '')
                converted_data[field] = ''.join(parse_json(summary_info_value)) if summary_info_value else ''
                    
            context['summary_info'] = converted_data
        else:
            context['summary_info'] = []

        easy_info = EasyDrugInfo.objects.filter(itemseq=item_seq).first()
        if easy_info:
            context['easy_info'] = easy_info
            easy_info_fields = ['efcyqesitm', 'usemethodqesitm', 'aptnWarnQesitm', 'atpnqesitm', 'intrcqesitm', 'seqesitm', 'depositmethodqesitm']
            for field in easy_info_fields:
                easy_info_value = getattr(easy_info, field, '')
                if easy_info_value:
                    sentences = split_sentences(easy_info_value)
                    context[f'{field}_easy_info'] = sentences
                else:
                    context[f'{field}_easy_info'] = []
        else:
            context['easy_info'] = []

        ingredients = self.object.item_ingr_name
        if ingredients:
            ingredient_list = re.split(r'/(?=(?:[^()]*\([^()]*\))*[^()]*$)', ingredients)
            ingredient_list = list(set([ingredient.replace(" ", "") for ingredient in ingredient_list]))
            colored_ingredients = [
                {"name": ing, "color_class": get_color_class(idx)} for idx, ing in enumerate(ingredient_list)
            ]
            context['ingredients'] = colored_ingredients
        else:
            context['ingredients'] = []
            
        context['page_type'] = 'detail'
        context['current_year'] = datetime.datetime.now().year

        return context

def parse_json(data):
    result = []
    try:
        data = json.loads(data)
    except json.JSONDecodeError:
        return [data]
    
    def recursive_parse(data, indent=0):
        if isinstance(data, dict):
            for key, value in data.items():
                if value in ("", {}, None):
                    continue
                if isinstance(value, (dict, list)):
                    tailwind_classes = f'ml-{indent} pt-2 text-sm leading-6'
                    result.append(f'<div class="{tailwind_classes}"><span class="font-base font-semibold text-gray-700">{key}</span>:</div>')
                    recursive_parse(value, indent + 4)
                else:
                    tailwind_classes = f'ml-{indent} pt-2 text-sm leading-6'
                    result.append(f'<div class="{tailwind_classes}"><span class="font-base font-semibold text-gray-700">{key}</span>: {value}</div>')
        elif isinstance(data, list):
            for item in data:
                recursive_parse(item, indent + 4)
        else:
            tailwind_classes = f'ml-{indent} text-sm text-gray-500 leading-6'
            result.append(f'<div class="{tailwind_classes}">{data}</div>')

    recursive_parse(data)
    return result

def get_color_class(index):
    colors = ["red", "orange", "amber", "lime", "green", "teal", "sky", "blue", "indigo", "purple", "fuchsia", "pink", "rose"]
    return colors[index % len(colors)]


def parse_paragraph(paragraph):
    if paragraph is None:
        return ''

    tag = paragraph.get('@tagName', 'p')
    text_indent = int(paragraph.get('@textIndent', '0') or 0) + 2
    margin_left = int(paragraph.get('@marginLeft', '0') or 0) + 2

    tailwind_classes = [
        'text-sm', 'text-gray-500',
        f'indent-{text_indent}' if text_indent else 'indent-2',
        f'ml-{margin_left}' if margin_left else 'ml-2'
    ]

    tailwind_class_str = ' '.join(filter(None, tailwind_classes))
    content = paragraph.get('#text', '').strip()
    if not content:
        return ''

    if tag == 'table':
        return parse_table(content)
    else:
        return f'<{tag} class="{tailwind_class_str}">{content}</{tag}>'


def parse_table(table_content):
    soup = BeautifulSoup(table_content, 'html.parser')
    rows = soup.find_all('tr')

    html_rows = []
    for i, row in enumerate(rows):
        cells = row.find_all(['td', 'th'])
        html_cells = []
        for cell in cells:
            cell_content = ''.join(str(elem) for elem in cell.contents).strip()
            cell_attributes = ' '.join(f'{k}="{v}"' for k, v in cell.attrs.items())
            if i == 0:  # Header row
                html_cells.append(f'<th {cell_attributes} class="px-4 py-2 border border-gray-300 bg-gray-100">{cell_content}</th>')
            else:
                html_cells.append(f'<td {cell_attributes} class="px-4 py-2 border border-gray-300">{cell_content}</td>')
        html_rows.append(f'<tr>{"".join(html_cells)}</tr>')

    return f'''
    <div class="overflow-x-auto my-4">
        <table class="w-full text-sm text-gray-500 border-collapse border border-gray-300">
            <tbody>
                {"".join(html_rows[0:])}
            </tbody>
        </table>
    </div>
    '''


def parse_article(article):
    if article is None:
        return ''

    title = article.get('@title', '')
    paragraphs = article.get('PARAGRAPH', [])
    if isinstance(paragraphs, dict):  # If there's only one paragraph
        paragraphs = [paragraphs]

    article_html = f'''
    <div class="mb-2">
        <p class="text-sm text-gray-700 mb-1">
            {title}
        </p>
        <div>
    '''
    for paragraph in paragraphs:
        article_html += parse_paragraph(paragraph) + '\n'
    article_html += '</div></div>\n'

    return article_html


def parse_section(section):
    if section is None:
        return ''

    articles = section.get('ARTICLE', [])
    if isinstance(articles, dict):  # If there's only one article
        articles = [articles]

    section_html = ''
    for article in articles:
        section_html += parse_article(article)

    return section_html


def parse_doc(doc):
    if doc is None:
        return ''

    sections = doc.get('SECTION', [])
    if isinstance(sections, dict):  # If there's only one section
        sections = [sections]

    doc_html = ''
    for section in sections:
        doc_html += parse_section(section)

    return doc_html


def xml_to_html(xml_string):
    try:
        xml_dict = xmltodict.parse(xml_string)
    except Exception as e:
        return ''

    doc = xml_dict.get('DOC', {})
    return parse_doc(doc)
