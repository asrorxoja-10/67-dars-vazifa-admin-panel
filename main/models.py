from django.db import models


class Muallif(models.Model):
    ism = models.CharField(max_length=120)
    tugilgan_yili = models.IntegerField()
    davlat = models.CharField(max_length=60)

    def __str__(self):
        return self.ism


class Janr(models.Model):
    nomi = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nomi


class Kitob(models.Model):
    TIL = [('uz', 'Oʻzbek'), ('ru', 'Rus'), ('en', 'Ingliz')]

    nomi = models.CharField(max_length=200)
    muallif = models.ForeignKey(Muallif, on_delete=models.CASCADE)
    janrlar = models.ManyToManyField(Janr)
    til = models.CharField(max_length=2, choices=TIL, default='uz')
    nashr_yili = models.IntegerField()
    narx = models.DecimalField(max_digits=9, decimal_places=2)
    mavjud = models.BooleanField(default=True)
    qoshilgan_sana = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nomi


class KitobNusxa(models.Model):
    HOLAT = [
        ('javonda', 'Javonda'),
        ('berilgan', 'Berilgan'),
        ('yoqolgan', "Yo'qolgan"),
    ]
    kitob = models.ForeignKey(Kitob, on_delete=models.CASCADE, related_name='nusxalar')
    inventar_raqami = models.CharField(max_length=50, unique=True)
    holati = models.CharField(max_length=10, choices=HOLAT, default='javonda')

    def __str__(self):
        return f"{self.kitob.nomi} - {self.inventar_raqami}"


class Ijara(models.Model):
    nusxa = models.ForeignKey(KitobNusxa, on_delete=models.CASCADE)
    oluvchi = models.CharField(max_length=150)
    olingan_sana = models.DateField(auto_now_add=True)
    qaytarilgan = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.oluvchi} -> {self.nusxa.inventar_raqami}"