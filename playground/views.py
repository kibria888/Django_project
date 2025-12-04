from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
#a request handler
 
def say_hello(request) :
    # we  can do allmost everything 
    #pull data from db ,transform ,send email etc
    return render(request ,'hello.html')