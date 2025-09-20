from django import forms

class SearchForm(forms.Form):
    query = forms.CharField(
        label='Search',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'block w-full p-3 ps-10 text-sm text-gray-900 border border-gray-300 rounded-full bg-white focus:ring-indigo-300 focus:border-indigo-300 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-indigo-300 dark:focus:border-indigo-300',
            'placeholder': '의약품명을 입력하세요.'
        })
    )
    
    def clean_query(self):
        query = self.cleaned_data.get('query')
        if len(query) < 2:
            raise forms.ValidationError(
                '검색어를&nbsp;<strong class="font-semibold">두 글자</strong>&nbsp;이상 입력하세요.',
                code='too_short')
        return query