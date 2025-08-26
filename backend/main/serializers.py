from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from main.models import Task

class userSerializers(serializers.ModelSerializer):
    name = serializers.SerializerMethodField(read_only=True)
    _id = serializers.SerializerMethodField(read_only=True)
    isAdmin = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = User
        fields = ['id','_id','username','email','name','isAdmin']

    def get__id(self, obj):
        return obj.id
  
    def get_isAdmin(self,obj):
        return obj.is_staff 
    
    def get_name(self, obj):
        name = obj.first_name
        if name == '':
            name = obj.email
        return name   


class userSerializersWithToken(userSerializers):
    token = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = User
        fields = ['id', '_id', 'username', 'email', 'name', 'isAdmin', 'token']   
       
    def get_token(self, obj):
        token = RefreshToken.for_user(obj)
        return str(token.access_token)
    

class taskSerializer(serializers.ModelSerializer):
     class Meta:
        model = Task
        fields = '__all__'
        # depth=1
        
class taskSerializerWithAssignee(serializers.ModelSerializer):
    
    assigned = serializers.SerializerMethodField()
    created = serializers.SerializerMethodField()
    
    class Meta:
        model = Task
        fields = '__all__'
        # depth=1
        
    def get_assigned(self, obj):
        user = User.objects.get(id=obj.assignee.id)
        return userSerializers(user, many=False).data
    
    def get_created(self, obj):
        user = User.objects.get(id=obj.created_by.id)
        return userSerializers(user, many=False).data
    
    
    



