from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer ,UserSerializer as BaseUserSerializer 

class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
         fields = ['username','password','email','first_name','last_name']
        
        

class UserSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        fields = ['username','password','email','first_name','last_name']       