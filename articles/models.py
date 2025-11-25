from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField
from bs4 import BeautifulSoup  # <-- import BeautifulSoup

# Helper function to clean inline width/height from img tags
def clean_img_dimensions(html_content):
    if not html_content:
        return html_content
    soup = BeautifulSoup(html_content, 'html.parser')
    for img in soup.find_all('img'):
        img.attrs.pop('width', None)
        img.attrs.pop('height', None)
    return str(soup)


# Main Featured Substack Article
class Article(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
    image = models.ImageField(upload_to='images/')
    date_published = models.DateField(auto_now_add=True)
    featured = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        self.content = clean_img_dimensions(self.content)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article_detail', args=[str(self.id)])


# Rangers Report
class RangersReport(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
    image = models.ImageField(upload_to='rangers/', blank=True, null=True)
    link = models.URLField(blank=True, null=True)
    date_published = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.content = clean_img_dimensions(self.content)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


# Troubadour
class TroubadourEntry(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
    image = models.ImageField(upload_to='troubadour/', blank=True, null=True)
    link = models.URLField(blank=True, null=True)
    date_published = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.content = clean_img_dimensions(self.content)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


# Old Ephraim
class OldEphraimSession(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextField()
    drive_url = models.URLField(blank=True, null=True, help_text="Paste the Google Drive link here")
    thumbnail_url = models.URLField(blank=True, null=True, help_text="Optional: image to use as card thumbnail")
    image = models.ImageField(upload_to='old-ephraim/', blank=True, null=True)
    date_published = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

    def embed_url(self):
        """
        Converts a Google Drive link to a playable embed link
        """
        if not self.drive_url:
            return''
        # Get the file ID from the link
        import re
        match = re.search(r'/d/([a-zA-Z0-9_-]+)', self.drive_url)
        if match:
            file_id = match.group(1)
            return f'https://drive.google.com/file/d/{file_id}/preview'
        return ''

    def get_thumbnail(self):
        """
        Returns the thumbnail url for the card.
        Priority:
        1. Explicit Thumbnail url field
        2. Auto-generated Google Drive thumbnail
        3. Image Field
        4. None
        """
        if self.thumbnail_url:
            return self.thumbnail_url
        if self.drive_url:
            import re
            match = re.search(r'/d/([a-zA-Z0-9_-]+)', self.drive_url)
            if match:
                file_id = match.group(1)
                return f'https://drive.google.com/thumbnail?id={file_id}'
        if self.image:
            return self.image.url
        return None