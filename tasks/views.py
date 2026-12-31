from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from tasks.models import Project,Task
from tasks.serializers import ProjectSerializers,TaskSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404


class ProjectListCreateView(APIView):
    def get(self,request):
        data= Project.objects.all()
        serializer=ProjectSerializers(data,many=True)
        return Response(serializer.data,status.HTTP_202_ACCEPTED)
    
    def post(self,request):
        serializer=ProjectSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("add successfully",status.HTTP_202_ACCEPTED)
        return Response("invalid data",status=status.HTTP_400_BAD_REQUEST)
    
class ProjectRetriveUpdateDeleteView(APIView):
    def get_objects(self,pk):
        return get_object_or_404(Project,id=pk)
#the method get_objects is used to get the objects of the project with the given id, 
# if not found it will return 404 error
#    to retrive a specific objects from the model project
    def get(self,request,pk):
        data=self.get_objects(pk)
        serializer=ProjectSerializers(data)
        return Response(serializer.data,status=status.HTTP_200_OK) 


