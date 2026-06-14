from rest_framework import serializers 

from .models import ConstructionCompany, Building, Comment


class ConstructionSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=200)

    def create(self, validated_data):
        construction = ConstructionCompany.objects.create(**validated_data)
        return construction
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.save()
        return instance
    


class BuildingSerializer(serializers. Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=200)
    description = serializers.CharField()
    adress = serializers.CharField()
    phone = serializers.CharField(max_length=13)
    constructioncompany_id = serializers.IntegerField()

    def create(self, validated_data):
        construction = Building.objects.create(**validated_data)
        return construction
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.adress = validated_data.get('adress', instance.adress)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.constructioncompany_id = validated_data.get('constructioncompany_id', instance.constructioncompany_id)
        instance.save()
        return instance
    

class CommentSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    text = serializers.CharField()
    building = serializers.IntegerField()
    user = serializers.IntegerField()

    def create(self, validated_data):
        comment = Comment.objects.create(**validated_data)
        return comment