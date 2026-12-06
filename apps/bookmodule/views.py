from django.shortcuts import render
from django.db.models import Q, Count, Sum, Avg, Max, Min
from .models import Book,Address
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
