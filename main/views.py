from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from rest_framework.generics import get_object_or_404


from .models import ConstructionCompany, Building, Comment
from .serializers import ConstructionSerializer, BuildingSerializer, CommentSerializer


class ConstructionApiView(APIView):
    def get(self, request, pk: int = None):
        if not pk:
            constructions = ConstructionCompany.objects.all()
            return Response(ConstructionSerializer(constructions, many=True).data)
        else:
            return Response(ConstructionSerializer(ConstructionCompany.objects.get(pk=pk)).data)
        

    def post(self, request: Request, pk: int = None):
        if not pk:
            name = request.data.get('name', None)
            if name:
                serializer = ConstructionSerializer(data=request.data)
                serializer.is_valid(raise_exception=True)
                construction = serializer.save()
                return Response(ConstructionSerializer(construction).data, status=status.HTTP_201_CREATED)
        else:
            return Response({'message': 'Method POST not allowed!'},
                            status=status.HTTP_405_METHOD_NOT_ALLOWED)
    

    def put(self, request: Request, pk: int = None):
        if not pk:
            return Response({'message': 'Method PUT not allowed!'},
                            status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            construction = get_object_or_404(ConstructionCompany, pk=pk)
            serializer = ConstructionSerializer(data=request.data, instance=construction)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(ConstructionSerializer(construction).data)
        

    def delete(self, request: Request, pk: int = None):
        construction = get_object_or_404(ConstructionCompany, pk=pk)
        construction.delete()
        return Response({'message': f'{construction.name} Deleted Successful!!!'},
                        status=status.HTTP_204_NO_CONTENT)
    


class BuildingApiView(APIView):
    def get(self, request, pk: int = None):
        if not pk:
            buildings = Building.objects.all()
            return Response(BuildingSerializer(buildings, many=True).data)
        else:
            return Response(BuildingSerializer(Building.objects.get(pk=pk)).data)
    
    def post(self, request: Request, pk: int = None):
        if not pk:
            name = request.data.get('name', None)
            description = request.data.get('description', None)
            adress = request.data.get('adress', None)
            phone = request.data.get('phone', None)
            constructioncompany_id = request.data.get('constructioncompany_id', None)
            if name and description and adress and phone and constructioncompany_id:
                serializer = BuildingSerializer(data=request.data)
                serializer.is_valid(raise_exception=True)
                building = serializer.save()
                return Response(BuildingSerializer(building).data, status=status.HTTP_201_CREATED)
        else:
            return Response({'message': 'Method POST not allowed!'},
                            status=status.HTTP_405_METHOD_NOT_ALLOWED)
    
    def put(self, request: Request, pk: int = None):
        if not pk:
            return Response({'message': 'Method PUT not allowed!'}, 
                            status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            building = get_object_or_404(Building, pk=pk)
            serializer = BuildingSerializer(data=request.data, instance=building)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(BuildingSerializer(building).data)
    
    def delete(self, request: Request, pk: int = None):
        building = get_object_or_404(Building, pk=pk)
        building.delete()
        return Response({'message': f'{building.name} Deleted Successful!'}, 
                        status=status.HTTP_204_NO_CONTENT)



class CommentApiView(APIView):
    def get(self, request, pk: int = None):
        if not pk:
            comment = Comment.objects.all()
            return Response(CommentSerializer(comment, many=True).data)
        else:
            return Response(CommentSerializer(Comment.objects.get(pk=pk)).data)
        
    def post(self, request: Request, pk: int = None):
        if not pk:
            return Response({'message': 'Method POST not allowed'}, 
                            status=status.HTTP_405_METHOD_NOT_ALLOWED)
        else:
            text = request.data.get('text', None)
            building = request.data.get('building', None)
            user = request.data.get('user', None)
            if text and building and user:
                serializer = CommentSerializer(data=request.data)
                serializer.is_valid(raise_exception=True)
                comment = serializer.save()
                return Response(CommentSerializer(comment).data, status=status.HTTP_201_CREATED)