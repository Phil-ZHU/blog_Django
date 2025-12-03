from urllib import request
from django.shortcuts import render,redirect,reverse
from django.http.response import JsonResponse
import string
import random
from django.core.mail import send_mail
from .models import CaptchaModel
from django.views.decorators.http import require_http_methods
from .forms import RegisterForm,LoginForm
from django.contrib.auth import get_user_model,login,logout
from django.contrib.auth.models import User

User = get_user_model()
@require_http_methods(['GET', 'POST'])
def bklogin(request):
    if request.method == 'GET':

        # 【修改点1】GET请求时初始化表单并传递给模板
        # 修改前：return render(request, 'login.html')
        form = LoginForm()
        return render(request, 'login.html', {'form': form})
    else:
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')

            # 【修改点2】为remember提供默认值False
            # 修改前：remember = form.cleaned_data.get('remember')
            remember = form.cleaned_data.get('remember', False)
            user = User.objects.filter(email=email).first()
            if user and user.check_password(password):
                # 登录
                login(request, user)

                # 正确处理记住我
                if remember:
                    # 设置会话有效期为7天
                    request.session.set_expiry(60 * 60 * 24 * 7)
                else:
                    # 浏览器关闭即失效
                    request.session.set_expiry(0)
                # # 用户是否要记住我
                # if not remember:
                #     # 如果没有点击记住我，那么就要设置过期时间为0，浏览器关闭就会过期
                #     request.session.set_expiry(0)
                #     # 如果点击了就什么都不做，使用默认的两周过期时间
                return redirect('/')
            else:
                print('邮箱或者密码错误')
                # form.add_error('email','邮箱或者密码错误')
                return render(request,'login.html',context={'form':form})
                # return redirect(reverse('zlauth:login'))
        # 【修改点4】添加表单验证失败的处理
        return render(request, 'login.html', {'form': form})

def zllogout(request):
    logout(request)
    return redirect('/')


@require_http_methods(['GET', 'POST'])
def register(request):
    if request.method == 'GET':
        return render(request, 'register.html')
    else:
        form=RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            User.objects.create_user(email=email,username=username,  password=password)
            return redirect(reverse('zlauth:login'))
        else:
            print(form.errors)
            # 重新跳转到登录页面 下面命令二选一
            return redirect(reverse('zlauth:register'))
            # return render(request, 'register.html', {'form': form})

def send_email_captcha(request):
    # ?email=XXXX
    email = request.GET.get('email')
    if not email:
        return JsonResponse({"code":400,"message":'请传入正确的邮箱'})
    # 生成验证码（取随机的4位阿拉伯数字）
    captcha = "".join(random.sample(string.digits,4))
    CaptchaModel.objects.update_or_create(email=email,defaults={'captcha':captcha})
    # print(captcha)
    send_mail("博客项目验证码",message=f"您的注册验证码是：{captcha}",recipient_list=[email],from_email=None)
    return JsonResponse({"code":200,"message":"邮箱验证发送成功"})