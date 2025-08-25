from django.contrib import admin
# Register your models here.

from .models import teacher  # Use 'teacher' if you kept the lowercase model name

admin.site.register(teacher)

from .models import category

admin.site.register(category)

from .models import feedbacks

admin.site.register(feedbacks)
