from django.shortcuts import render,redirect, get_object_or_404
from django.db.models import Q,F, Count, Sum, Avg, Max, Min
from .models import Book,Address, Publisher, Author, Book9
from .forms import BookForm
def index(request):
    return render(request, "bookmodule/index.html")
def list_books(request):
    return render(request, 'bookmodule/list_books.html')
def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')
def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')
def links(request):
    return render(request,'bookmodule/link.html')
def formatting(request):
    return render(request,'bookmodule/formatting.html')
def listing(request):
    return render(request,'bookmodule/listing.html')
def table(request):
    return render(request,'bookmodule/table.html')
def search(request):
     if request.method == "POST":
             string = request.POST.get('keyword').lower()
             isTitle = request.POST.get('option1')
             isAuthor = request.POST.get('option2')
             books = __getBooksList()
             newBooks = []
             for item in books:
                 contained = False
                 if isTitle and string in item['title'].lower(): contained = True
                 if not contained and isAuthor and string in item['author'].lower():contained = True
                 if contained: newBooks.append(item)
             return render(request, 'bookmodule/bookList.html', {'books':newBooks})
     return render(request,'bookmodule/search.html')

def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    books=[] 
    books.append(book1) 
    books.append(book2) 
    books.append(book3)
    return(book1,book2,book3)
def simple_query(request):
    mybooks=Book.objects.filter(title__icontains='and') # <- multiple objects
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})
def complex_query(request):
    mybooks=books=Book.objects.filter(author__isnull =False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')
def task1(request):
    mybooks = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})

def task2(request):
    mybooks = Book.objects.filter(
    Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu')))
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})
def task3(request):
    mybooks = Book.objects.filter(
        ~Q(edition__gt=3) & (~Q(title__icontains='qu') | ~Q(author__icontains='qu')) )
    return render(request, 'bookmodule/bookList.html',{'books':mybooks})
def task4(request):
    mybooks = Book.objects.order_by('title')          # A -> Z
    return render(request, 'bookmodule/bookList.html',{'books':mybooks})
def task5(request):
    stats = Book.objects.aggregate(
        count=Count('id'),          
        total=Sum('price'),         
        avg=Avg('price'),           
        max=Max('price'),           
        min=Min('price'),           
    )
    return render(request, 'bookmodule/task5.html', {'stats': stats})
def task7(request):
    cities = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/task7.html', {'cities': cities})
def lab9_task1(request):
    total = Book9.objects.aggregate(total=Sum('quantity'))['total'] or 1 
    books = Book9.objects.annotate(percentage=F('quantity') * 100.0 / total)
    return render(request, 'bookmodule/lab9_task1.html', {'books': books, 'total': total})
def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('books__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})
def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_date=Min('books__pubdate'))
    for p in publishers:
        p.oldest_book = p.books.order_by('pubdate').first() 
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
    avg_price=Avg('books__price'),
    min_price=Min('books__price'),
    max_price=Max('books__price'),
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})
def lab9_task5(request):
    high = Q(books__rating__gte=4)
    publishers = Publisher.objects.annotate(
    high_count=Count('books', filter=high),
    high_quantity=Sum('books__quantity', filter=high),
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})
def lab9_task6(request):
    cond = Q(books__price__gt=50) & Q(books__quantity__lt=5) & Q(books__quantity__gte=1)
    publishers = Publisher.objects.annotate(count=Count('books', filter=cond))
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})
def p1_list(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/p1_list.html', {'books': books})
def p1_add(request):
    if request.method == 'POST': 
        Book.objects.create(
        title=request.POST.get('title'),
        author=request.POST.get('author'),
        price=float(request.POST.get('price') or 0),
        edition=int(request.POST.get('edition') or 1),
        )
        return redirect('books.p1_list')
    return render(request, 'bookmodule/p1_form.html', {'book': None})
def p1_edit(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = float(request.POST.get('price') or 0)
        book.edition = int(request.POST.get('edition') or 1)
        book.save() 
        return redirect('books.p1_list')
    return render(request, 'bookmodule/p1_form.html', {'book': book})
def p1_delete(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.p1_list')
def p2_list(request):
    return render(request, 'bookmodule/p2_list.html', {'books': Book.objects.all()})

def p2_add(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('books.p2_list')
    return render(request, 'bookmodule/p2_form.html', {'form': form, 'title': 'Add Book'})
def p2_edit(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('books.p2_list')
    return render(request, 'bookmodule/p2_form.html', {'form': form, 'title': 'Edit Book'})
def p2_delete(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.delete()
        return redirect('books.p2_list')
    return render(request, 'bookmodule/p2_delete.html', {'book': book})
