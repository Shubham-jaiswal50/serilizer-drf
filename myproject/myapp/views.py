from django.shortcuts import render
from .models import *
from django.http import JsonResponse, HttpResponse
from .serializers import *
from rest_framework import serializers
import io
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from rest_framework.renderers import JSONRenderer
import json

# @csrf_exempt
# def student(request):
#     if request.method=="POST":
#         bytedata=request.body
#         print(bytedata)
#         print(type(bytedata))
#         jsondata = io.BytesIO(bytedata)
#         print(jsondata)
        
#         print(type(jsondata))
#         pythondata = JSONParser().parse(jsondata)
#         print(pythondata)
#         print(type(pythondata))

#         myobj=studentserializer(data=pythondata)
#         if myobj.is_valid():
#             myobj.save()
#             return HttpResponse("datasaved successfully")
#         else:
#             return HttpResponse(myobj.errors)    

#     elif request.method=="GET":
#         data=Student.objects.all().values()
#         j_data = list(data)
#         return HttpResponse(j_data)
        # print(data)
        # xy=studentserializer(data ,many=True)
        # jsondata = JSONRenderer().render(xy.data)
        # print(jsondata)  #  ye byte format me data aega 
        # print(type(jsondata))
        # return HttpResponse(jsondata,content_type="application/json")
    # return  HttpResponse("Invalid request")


@csrf_exempt
def studentdetail(request,pk):
        #  bytedata=request.body
        #  print(bytedata)
        #  print(type(bytedata))
        #  jsondata = io.BytesIO(bytedata)
        #  print(jsondata)
         
        #  print(type(jsondata))
        #  pythondata = JSONParser().parse(jsondata)
        #  print(pythondata)
        #  print(type(pythondata))

        #  serializers=studentserializer(x,data=pythondata,partial=True)
        #  if serializers.is_valid():
            
        #         serializers.save()
        #         return HttpResponse("data update successfully")
        #  else:
        #     return HttpResponse(serializers.errors)   
        user = Student.objects.filter(id=pk) 
        if not user:
            return JsonResponse("invalid user")
        else:
            request.method=="PUT"
            json_data=request.body
            p_data = json.loads(json_data)
            print(p_data)
            if  'name' in p_data and 'age' in p_data:
                n = p_data.get('name')
                a = p_data.get('age')
                old_data = Student.objects.get(id=pk)
                old_data.name = n
                old_data.age = a
                old_data.save()
                msg="object Updated"
                return JsonResponse(msg,safe=False)
            else:
                msg="some Required Field Are missing"
                return JsonResponse(msg,safe=False)
        return JsonResponse("invalid data my",safe=False)
        
    # elif request.method == "PATCH":
    #      b=request.body
    #      print(b)
    #      print(type(b))
    #      json = io.BytesIO(b)
    #      print(json)
         
    #      print(type(json))
    #      pdata = JSONParser().parse(json)
    #      print(pdata)
    #      print(type(pdata))

    #      patchserializers=studentserializer(x,data=pdata,partial=True)
    #      if patchserializers.is_valid():

            
    #         patchserializers.save()
    #         return HttpResponse("data partially update successfully")
    #      else:
    #         return HttpResponse(patchserializers.errors)
       

    # elif request.method=="GET":
    #     getdata=studentserializer(x)
    #     print(getdata)
    #     print(getdata.data)
    #     print(type(getdata.data))
    #     print(type(getdata))  # ye serilizer object h 
    #     jsondata = JSONRenderer().render(getdata.data)
    #     print(jsondata)  #  ye byte format me data aega 
    #     print(type(jsondata))
    #     return HttpResponse(jsondata,content_type="application/json")
  
    # return JsonResponse("invalid data",safe=False)