from django import forms
from .models import Blog  # 必须导入 Blog 模型
class PubBlogForm(forms.Form):
    title = forms.CharField(max_length=200,min_length=2)
    content = forms.CharField(min_length=2)
    category = forms.IntegerField()
