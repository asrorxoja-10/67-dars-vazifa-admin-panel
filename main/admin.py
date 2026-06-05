from django.contrib import admin
from .models import Muallif, Janr, Kitob, KitobNusxa, Ijara

admin.site.register(Janr)


@admin.action(description='Tanlanganlarni mavjud deb belgilash')
def mavjud_qilish(modeladmin, request, queryset):
    soni = queryset.update(mavjud=True)
    modeladmin.message_user(request, f'{soni} ta kitob yangilandi')


@admin.action(description='Narxni 10 foiz tushirish')
def chegirma(modeladmin, request, queryset):
    for kitob in queryset:
        kitob.narx = kitob.narx * 0.9
        kitob.save()
    modeladmin.message_user(request, f'Tanlangan {queryset.count()} ta kitobning narxi 10 foizga tushirildi')


class NusxaInline(admin.TabularInline):
    model = KitobNusxa
    extra = 1


@admin.register(Muallif)
class MuallifAdmin(admin.ModelAdmin):
    search_fields = ('ism',)


@admin.register(Kitob)
class KitobAdmin(admin.ModelAdmin):
    list_display = ('nomi', 'muallif', 'nashr_yili', 'narx', 'mavjud', 'nusxalar_soni')
    list_editable = ('narx', 'mavjud')
    list_per_page = 20
    date_hierarchy = 'qoshilgan_sana'
    autocomplete_fields = ('muallif',)

    list_filter = ('mavjud', 'til', 'janrlar', 'nashr_yili')
    search_fields = ('nomi', 'muallif__ism')
    ordering = ('-nashr_yili',)
    readonly_fields = ('qoshilgan_sana',)

    fieldsets = (
        ('Asosiy ma\'lumot', {
            'fields': ('nomi', 'muallif', 'janrlar'),
        }),
        ('Qo\'shimcha', {
            'fields': ('til', 'nashr_yili', 'narx', 'mavjud', 'qoshilgan_sana'),
            'classes': ('collapse',),
        }),
    )

    inlines = [NusxaInline]
    actions = [mavjud_qilish, chegirma]

    @admin.display(description='Nusxalar soni')
    def nusxalar_soni(self, obj):
        return obj.nusxalar.count()


@admin.register(Ijara)
class IjaraAdmin(admin.ModelAdmin):
    list_display = ('nusxa', 'oluvchi', 'olingan_sana', 'qaytarilgan')
    list_filter = ('qaytarilgan',)