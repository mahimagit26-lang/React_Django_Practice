from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializer import BookSerializer

#here we are defining what kind of request we have here 
#for now we are working with GET which helps in getting 
#every single book that we have in this Book table
@api_view(['GET'])
#Now we created a function called get_books and
#by using request as argument parameter we can get request made by user.
def get_books(request):
    #in django Book=name of the model, objects.all()=and the all()function will return all of the entries of our table/model.
    books = Book.objects.all()

    #i want to serialize the data:
        #we are converting from Json to pthon models
        #and we are also converting from the model data/table data to actual JSON.

    serializedData = BookSerializer(books, many=True).data
    return Response(serializedData)

#get is used for reading the data and
#post is used for creating and altering data
@api_view(['POST'])
def create_book(request):
    data = request.data
    serializer = BookSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
