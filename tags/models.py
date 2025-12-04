from django.db import models

from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey


class Tag(models.Model) :
    tag = models.TextField()

class TagItem(models.Model):
    tag = models.ForeignKey(Tag ,on_delete=models.CASCADE)
    content_type = models.ForeignKey(ContentType ,on_delete = models.CASCADE)
    object_id = models.PositiveSmallIntegerField()
    content_object = GenericForeignKey()