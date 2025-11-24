from django.db import models
from django.core.validators import EmailValidator
from django.utils import timezone


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    model = models.CharField(max_length=100, verbose_name='Модель')
    release_date = models.DateField(verbose_name='Дата выхода на рынок')

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        return f"{self.name} ({self.model})"


class NetworkNode(models.Model):
    FACTORY = 0
    RETAIL = 1
    INDIVIDUAL = 2

    NODE_TYPES = (
        (FACTORY, 'Завод'),
        (RETAIL, 'Розничная сеть'),
        (INDIVIDUAL, 'Индивидуальный предприниматель'),
    )

    name = models.CharField(max_length=100, verbose_name='Название')
    node_type = models.IntegerField(choices=NODE_TYPES, verbose_name='Тип звена')
    email = models.EmailField(validators=[EmailValidator()], verbose_name='Email')
    country = models.CharField(max_length=100, verbose_name='Страна')
    city = models.CharField(max_length=100, verbose_name='Город')
    street = models.CharField(max_length=100, verbose_name='Улица')
    house_number = models.CharField(max_length=20, verbose_name='Номер дома')
    supplier = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True,
                                 verbose_name='Поставщик', related_name='children')
    debt = models.DecimalField(max_digits=15, decimal_places=2, default=0,
                               verbose_name='Задолженность перед поставщиком')
    products = models.ManyToManyField(Product, verbose_name='Продукты')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Время создания')

    @property
    def hierarchy_level(self):
        if self.supplier is None:
            return 0
        return self.supplier.hierarchy_level + 1

    class Meta:
        verbose_name = 'Звено сети'
        verbose_name_plural = 'Звенья сети'

    def __str__(self):
        return f"{self.get_node_type_display()}: {self.name}"
