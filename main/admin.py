from django.contrib import admin

from .models import ConstructionCompany, Building

admin.site.register([ConstructionCompany, Building])