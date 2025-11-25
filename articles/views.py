from django.shortcuts import render, get_object_or_404
from .models import Article, RangersReport, TroubadourEntry, OldEphraimSession


def home (request):

    latest_article = Article.objects.filter(featured=True).first()

    if not latest_article:
        latest_article = Article.objects.order_by('-date_published').first()

    #Latest entries from each section is the default
    latest_ranger = RangersReport.objects.filter(image__isnull=False).order_by('-date_published').first()
    latest_troubadour = TroubadourEntry.objects.filter(image__isnull=False).order_by('-date_published').first()
    latest_ephraim = OldEphraimSession.objects.filter(image__isnull=False).order_by('-date_published').first()

    sections = [
        {
            'title': "The Rangers Report",
            'content': latest_ranger.content if latest_ranger else "General outdoorsy/adventurous news",
            'image': latest_ranger.image.url if (latest_ranger and latest_ranger.image) else "/media/images/rangers_default.jpg",
            'url': latest_ranger.link if (latest_ranger and latest_ranger.link) else '/rangers-report/',
        },
        {
            'title': "Troubadour Journal",
            'content': latest_troubadour.content if latest_troubadour else "Music recommendations, movie thoughts, art discussions",
            'image': latest_troubadour.image.url if (latest_troubadour and latest_troubadour.image) else "/media/images/troubadour_default.jpg",
            'url': latest_troubadour.link if (latest_troubadour and latest_troubadour.link) else '/troubadour-journal/',
        },
        {
            'title': "The Old_Ephraim Sessions",
            'content': latest_ephraim.description if latest_ephraim else "Interviews and stories",
            'image': latest_ephraim.image.url if (latest_ephraim and latest_ephraim.image) else "/media/images/Bear.webp",
            'url': latest_ephraim.embed_url() if (latest_ephraim and latest_ephraim.embed_url()) else '/old-ephraim/',
            'object': latest_ephraim,
        }
    ]
    return render(request, 'articles/home.html', {
        'article': latest_article,
        'sections': sections
    })


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'articles/article_detail.html', {'article': article})

def rangers_report(request):
    latest_ranger = RangersReport.objects.order_by('-date_published').first()
    return render(request, 'articles/rangers_report.html', {'report': latest_ranger})

def troubadour_journal(request):
    latest_entry = TroubadourEntry.objects.order_by('-date_published').first()
    return render(request, 'articles/troubadour_journal.html', {'entry': latest_entry})

def old_ephraim(request):
    session = OldEphraimSession.objects.order_by('date_published')
    return render(request, 'articles/old_ephraim.html', {'sessions': sessions})

def old_ephraim_list(request):
    sessions = OldEphraimSession.objects.all().order_by('-date_published')
    return render(request, 'articles/old_ephraim.html', {'sessions': sessions})

def ephraim_detail(request, pk):
    session = get_object_or_404(OldEphraimSession, pk=pk)
    return render(request, 'articles/ephraim_detail.html', {'session': session})

def article_list(request):
    articles = Article.objects.all().order_by('-date_published')
    return render(request, 'articles/article_list.html', {'articles': articles})

def rangers_list(request):
    reports = RangersReport.objects.order_by('-date_published')
    return render(request, 'articles/rangers_list.html', {'reports': reports})

def rangers_detail(request, pk):
    report = get_object_or_404(RangersReport, pk=pk)
    return render(request, 'articles/rangers_detail.html', {'report': report})

def troubadour_list(request):
    entries = TroubadourEntry.objects.order_by('-date_published')
    return render(request, 'articles/troubadour_list.html', {'entries': entries})

def troubadour_detail(request, pk):
    entry = get_object_or_404(TroubadourEntry, pk=pk)
    return render(request, 'articles/troubadour_detail.html', {'entry': entry})

def about(request):
    return render(request, 'articles/about.html')

def contact(request):
    return render(request, 'articles/contact.html')