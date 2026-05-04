from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.views import Response
# Create your views here.

# method : post
# url : localhost:8000/api/add/
# {num1 = 100, num2 = 200}, result = 300

class AdditionView(APIView):

    def post(self,request,*args,**kwargs):

        form_data = request.data

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 + n2

        return Response(data = {"message":result})
    

    # method : post
    # url : localhost:8000/api/add/
    # {num1 = 100, num2 = 200} , result = -100
    

class SubtractionView(APIView):

    def post(self,request,*args,**kwargs):

        form_data = request.data

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 - n2

        return Response({"message":result})
    

    
# method : post
    # url : localhost:8000/api/mul/
    # {num1 = 10, num2 = 2} , result =20


class MultiplicationView(APIView):

    def post(self,request,*args,**kwargs):

        form_data = request.data

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 * n2

        return Response({"message":result})
    
    
    # method : post
    # url : localhost:8000/api/mul/
    # {num1 = 10, num2 = 2} , result =5.0


class DivisionView(APIView):

    def post(self,request,*args,**kwargs):

        form_data = request.data

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 / n2

        return Response({"message":result})
    


    # method : post
    # url : localhost:8000/api/floordiv/
    # {num1 = 10, num2 = 2} , result =5

    

class FloorDivisionView(APIView):

    def post(self,request,*args,**kwargs):

        form_data = request.data

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 // n2

        return Response({"message":result})
    

    # method : post
    # url : localhost:8000/api/oddeven/

class OddevenView(APIView):

    def post(self,request,*args,**kwargs):

        form_data = request.data

        n1 = form_data.get("num1")

        result = "Even" if n1 % 2 == 0 else "Odd"

        return self.response({"message":result})
    
    
    