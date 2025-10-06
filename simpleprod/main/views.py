from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms import ArticleForm

def index(request):
    articles = Article.objects.all().order_by('-publish_at')
    return render(request,'main/index.html', {'articles':articles})
def article_detail(request, article_id):
    article = get_object_or_404(Article, id = article_id)
    return render(request, 'main/detail.html', {'article': article})
def add_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
        else:
            form = ArticleForm()
        return render(request, 'main/add_article.html', {'form': form})
    else:
        form = ArticleForm()
    return render(request, 'main/add_article.html', {'form': form})