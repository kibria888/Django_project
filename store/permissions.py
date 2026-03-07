from rest_framework import permissions



class AdminOrReadOnly(permissions.BasePermission):

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)
    



class AdminOrUserRead(permissions.BasePermission):
    def has_permission(self,request,view):
        if request.method in permissions.SAFE_METHODS:
            return bool(request.user and request.user.is_authenticated)
        else :
            return bool(request.user and request.user.is_staff)


class AdminDelorUser(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method == 'DELETE':
            return bool(request.user and request.user.is_staff)
        else:
            return bool(request.user and request.user.is_authenticated)
        
class FullDjangoMOdelPermissions(permissions.DjangoModelPermissions):
     perms_map = {
        'GET': ['%(app_label)s.view_%(model_name)s'],
        'OPTIONS': [],
        'HEAD': [],
        'POST': ['%(app_label)s.add_%(model_name)s'],
        'PUT': ['%(app_label)s.change_%(model_name)s'],
        'PATCH': ['%(app_label)s.change_%(model_name)s'],
        'DELETE': ['%(app_label)s.delete_%(model_name)s'],
    }


class HistoryPermission(permissions.BasePermission):
    def has_permission(self, request, view):
       return bool(request.user  and request.user.has_perm('store.view_history') )  #store  lekha ta je kn mandatorybujlam na may be oije database e app er naam sathe save hoy tai ..obosso customer naam tao to save hoy
    
