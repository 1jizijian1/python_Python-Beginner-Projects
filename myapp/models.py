from django.db import models

# Create your models here.
#example2
class Admin(models.Model):
    """管理员表"""
    username = models.CharField(verbose_name='用户名',max_length=16)
    password = models.CharField(verbose_name='密码',max_length=64)

class Department(models.Model):
    """部门表"""
    title = models.CharField(verbose_name='标题', max_length=16)

    def __str__(self):
        return self.title

class AssetSet(models.Model):
    """资产表"""
    name=models.CharField(verbose_name='名称',max_length=32)
    price=models.IntegerField(verbose_name='价格')
    category = models.SmallIntegerField(verbose_name='资产类型',choices=((1,'办公类'),(2,'3c类'),(3,"房产")))
    """外键约束"""
    depart= models.ForeignKey(verbose_name='所属部门',to='Department',to_field='id',on_delete=models.CASCADE)

class User(models.Model):
    name=models.CharField(verbose_name='姓名',max_length=32)
    age=models.CharField(verbose_name='年龄',max_length=16)
    mobile=models.CharField(verbose_name='手机号码',max_length=32)
    email=models.EmailField(verbose_name='邮箱',max_length=128)
    gender=models.SmallIntegerField(verbose_name='性别',choices=((1,'男'),(2,'女')))
    depart = models.ForeignKey(verbose_name='所属部门', to='Department', to_field='id', on_delete=models.CASCADE)