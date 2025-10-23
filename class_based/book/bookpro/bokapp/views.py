from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .models import Book
from .forms import BookForm
from django.urls import reverse_lazy
class BookListView(ListView):
    model=Book
    template_name='book_list.html'
    context_object_name='books'

class BookDetailView(DetailView):
    model=Book
    form_class=BookForm
    template_name='book_details.html'
class BookCreateView(CreateView):
    model=Book
    form_class=BookForm
    template_name='book_form.html'
class BookUpdateView(UpdateView):
    model=Book
    form_class=BookForm
    template_name='book_update.html'
class BookDeleteView(DeleteView):
    model=Book
    template_name='book_delete.html'
    success_url=reverse_lazy('book-list')




