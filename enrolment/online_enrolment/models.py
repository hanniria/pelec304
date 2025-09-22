from django.db import models

# class TestingDatabase(models.Model):
#     first_name = models.CharField(max_length=100)
#     last_name = models.CharField(max_length=100)
#     registration_date = models.DateField(auto_now_add=True)

    # def _str_(self):
    #     return f"{self.first_name}"
class Account(models.Model):
    name = models.CharField(max_length=100, null=True)
    address = models.CharField(max_length=100, null=True)
    contacts = models.CharField(max_length=11, null=True)
    father = models.CharField(max_length=100, null=True)
    mother = models.CharField(max_length=100, null=True)

    def _str_(self):
        return f"{self.name}"
class Mothers_details(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    middle_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    age = models.CharField(max_length=100, null=True)
    contacts = models.CharField(max_length=100, null=True)
    def __str__(self):
        return f"{self.first_name}"
    
class Fathers_detail(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    middle_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    age = models.CharField(max_length=100, null=True)
    contacts = models.CharField(max_length=100, null=True) 
    def __str__(self):
        return f"{self.first_name}"
class Guardian_detail(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    middle_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    age = models.CharField(max_length=100, null=True)
    contacts = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f"{self.first_name}"
class Adviser_detail(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    middle_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    age = models.CharField(max_length=100, null=True)
    contacts = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f"{self.first_name}"
class Sub_Teacher_detail(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    middle_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    age = models.CharField(max_length=100, null=True)
    contacts = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f"{self.first_name}"