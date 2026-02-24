from django.shortcuts import render, redirect

from myapp import models
from utils.pagination import Pagination


# Create your views here.
def home(request):
    #1.去request中可以获取请求的数据

    #2.做业务处理

    #3.给浏览器返回内容
    #return HttpResponse("Hello World")

    #django寻找html的顺序
    info=['数学','语文','英语']
    info2={'张三','李四','王五'}
    return render(request, 'home.html', {'info':info,'info2':info2})


def login(request):
    # 处理POST请求（表单提交）
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # 验证用户名和密码
        admin_object = models.Admin.objects.filter(username=username, password=password).first()
        if admin_object:
            print('当前用户信息：', admin_object.id,admin_object.username, admin_object.password)
            request.session['user_info'] = {"id":admin_object.id,"username":admin_object.username}

            return redirect('/depart/list/')
        else:
            # 密码错误时，返回登录页并显示错误信息
            return render(request, 'login.html', {'error': '用户名或密码错误'})

    # 处理GET请求（首次访问页面）
    return render(request, 'login.html')

def depart_list(request):
    field_list = [
        ("title__contains", "标题"),
    ]

    allowed_fields = {item[0] for item in field_list}
    field = request.GET.get("field") or field_list[0][0]
    if field not in allowed_fields:
        field = field_list[0][0]

    key = (request.GET.get("key") or "").strip()
    condition = {}
    if key:
        condition[field] = key

    base_queryset = models.Department.objects.filter(**condition).order_by("-id")
    page_object = Pagination(request, base_queryset, page_size=10, plus=5)
    return render(
        request,
        "depart_list.html",
        {
            "queryset": page_object.page_queryset,
            "pager_string": page_object.pager_string,
            "key": key,
            "field": field,
            "field_list": field_list,
        },
    )

def asset_list(request):
    field_list = [
        ("name__contains", "标题"),
        ("depart__title__contains", "所属部门"),
    ]

    allowed_fields = {item[0] for item in field_list}
    field = request.GET.get("field") or field_list[0][0]
    if field not in allowed_fields:
        field = field_list[0][0]

    key = (request.GET.get("key") or "").strip()
    condition = {}
    if key:
        condition[field] = key

    queryset = models.AssetSet.objects.filter(**condition).order_by("-id")
    page_object = Pagination(request, queryset, page_size=10, plus=5)
    return render(
        request,
        "asset_list.html",
        {"queryset": page_object.page_queryset,"pager_string": page_object.pager_string, "key": key, "field": field, "field_list": field_list},
    )


def logout(request):
    request.session.clear()
    return redirect('/login/')

def depart_add(request):
    if request.method == 'GET':
        return render(request, 'depart_add.html')

    #获取标题数
    title=request.POST.get('title')
    #保存到数据库
    models.Department.objects.create(title=title)
    return redirect('/depart/list/')

def depart_delete(request):
    did = request.GET.get('did')
    models.Department.objects.filter(id=did).delete()
    return redirect('/depart/list/')

def depart_edit(request, depart_object=None):
    if request.method == 'GET':
        did=request.GET.get('did')
        depart_object = models.Department.objects.filter(id=did).first()
        return render(request, 'depart_edit.html', {'title':depart_object.title,'id':depart_object.id})
    did = request.GET.get('did')
    title = request.POST.get('title')
    models.Department.objects.filter(id=did).update(title=title)
    return redirect('/depart/list/')

from django import forms
class AssetForm(forms.ModelForm):
    class Meta:
        model = models.AssetSet
        fields = ['name','price','category','depart']

    def __init__(self, *args, **kwargs):
        super(AssetForm, self).__init__(*args, **kwargs)
        for name,field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

def asset_add(request):
    if request.method == 'GET':
        form = AssetForm()
        return render(request, 'asset_add.html', {'form':form})

    form = AssetForm(data= request.POST)
    if form.is_valid():
        form.save()
        return redirect('/asset/list/')

    else:
        #print(form.errors.as_json())
        #填写正确的值提交了，不正确的没提交，跳转回原页面
        return render(request, 'asset_add.html', {'form':form})

def asset_edit(request):
    aid = request.GET.get('aid')
    asset_object = models.AssetSet.objects.filter(id=aid).first()
    if request.method == 'GET':
        form = AssetForm(instance=asset_object)
        return render(request, 'asset_edit.html',{'form':form})

    form = AssetForm(data= request.POST, instance=asset_object)
    if form.is_valid():
        form.save()
        return redirect('/asset/list/')
    else:
        return render(request, 'asset_edit.html', {'form':form})

def asset_delete(request, aid):
    models.AssetSet.objects.filter(id=aid).delete()
    return redirect('/asset/list/')

def user_list(request):
    field_list = [
        ("name__contains", "姓名"),
        ("email__contains", "邮箱"),
        ("mobile__contains", "手机号"),
    ]

    allowed_fields = {item[0] for item in field_list}
    field = request.GET.get("field") or field_list[0][0]
    if field not in allowed_fields:
        field = field_list[0][0]

    key = (request.GET.get("key") or "").strip()
    condition = {}
    if key:
        condition[field] = key

    queryset = models.User.objects.filter(**condition).order_by("-id")
    page_object = Pagination(request,queryset,page_size=10,plus=5)

    return render(
        request,
        "user_list.html",
        {"queryset": page_object.page_queryset,'pager_string':page_object.pager_string, "key": key, "field": field, "field_list": field_list},
    )

class UserModelForm(forms.ModelForm):
    class Meta:
        model = models.User
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super(UserModelForm, self).__init__(*args, **kwargs)
        for name,field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

    def clean_mobile(self):
        from django.core.exceptions import ValidationError
        import re
        value = self.cleaned_data['mobile']
        if not re.match('^1[3589]\d{9}$',value):
            raise ValidationError('手机格式错误')

        #如果是编辑的话，条件：不能和其他的手机号相同
        if self.instance.pk: #pk是主键
            #编辑
            exists = models.User.objects.filter(mobile=value).exclude(pk=self.instance.pk).exists()
        else:
            #添加
            exists = models.User.objects.filter(mobile=value).exists()
        if exists:
            raise ValidationError('手机号已存在')

        return value

def user_add(request):
    if request.method == 'GET':
        form = UserModelForm()
        return render(request, 'user_add.html', {'form':form})

    form = UserModelForm(data= request.POST)
    if form.is_valid():
        form.save()
        return redirect('/user/list/')

    else:
        #print(form.errors.as_json())
        #填写正确的值提交了，不正确的没提交，跳转回原页面
        return render(request, 'user_add.html', {'form':form})

def user_edit(request,uid):
    user_object = models.User.objects.filter(id=uid).first()
    if request.method == 'GET':
        form = UserModelForm(instance=user_object)
        return render(request, 'user_edit.html', {'form':form})

    form = UserModelForm(request.POST, instance=user_object)
    if form.is_valid():
        form.save()
        return redirect('/user/list/')
    else:
        return render(request, 'user_edit.html', {'form':form})

def user_delete(request, uid):
    models.User.objects.filter(id=uid).delete()
    return redirect('/user/list/')
