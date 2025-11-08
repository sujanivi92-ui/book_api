from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

# 👇 Add a simple home view
def home(request):
    return HttpResponse("<h1>📚 Welcome to the Book Management API</h1><p>Use <a href='/api/books/'>/api/books/</a> to access the API.</p>")

urlpatterns = [
    path('', home, name='home'),               # ✅ Root URL now handled
    path('admin/', admin.site.urls),           # Admin panel
    path('api/', include('books.urls')),       # API routes from the books app
]
