<<<<<<< HEAD
from django.core.mail import send_mail
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student,Department,Employee,password,Query
from django.contrib import messages
import random
from django.views.decorators.cache import never_cache


# Create your views here.

def base(req):
    return render(req,'base.html')
def landing(req):
    return render(req,'landing.html')

def home(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        return render(req, 'home.html', {'data': data})
    return render(req,'home.html')

def service(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        return render(req, 'service.html', {'data': data})
    return render(req,'service.html')

def about(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        return render(req, 'about.html', {'data': data})
    return render(req,'about.html')

def contact(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        return render(req, 'contact.html', {'data': data})
    return render(req,'contact.html')
@never_cache             
def login(req):
    print(req.method)
    if req.method == 'POST':
        e = req.POST.get('email')
        p = req.POST.get('password')

        print(e,p)
        print(type(p))
        if e == 'admin@gmail.com' and p == 'admin123':
            req.session['admin_e'] = e
            req.session['admin_n'] = 'Admin'
            return redirect('adminpanel')

        
        user = Employee.objects.filter(email=e)
        print(user)
        if user:
            userdata=Employee.objects.get(email=e)
            print(type(userdata.contact),type(p),p,userdata.contact)
            if p == userdata.contact:
                req.session['user_id'] = userdata.id
                print('userpanel')
                return redirect('userpanel')
            else:
                req.session['y'] = 'Email and password do not match'
        else:
            req.session['y'] = 'User does not exist'

        return redirect('login')

    y = req.session.pop('y', '')
    return render(req, 'login.html', {'y': y})        
       
def adminpanel(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        if 'q_id' in req.session:
            id = req.session.get('q_id')
            q_data = Query.objects.get(id=id)
            return render(req, 'adminpanel.html', {'data': data,'data1':q_data})
        return render(req, 'adminpanel.html', {'data': data})

    
    elif 'user_id' in req.session:
        user = Student.objects.get(id=req.session['user_id'])
        data = {
            'name': user.name,
            'email': user.email,
            'contact': user.contact,
        }
        return render(req, 'dashboard.html', {'data': data})

    return redirect('login')

@never_cache
def logout(req):
    return redirect('logout1')
    
def logout1(req):
    if 'admin_e' in req.session:
        req.session.flush()
        return redirect('landing')
    
    return redirect('login')
    
def add_department(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        return render(req, 'adminpanel.html', {'data': data,'add_department':'add_department'})
    
def d_data(req):
    if req.method=='POST':
        n=req.POST.get('d_name')
        h=req.POST.get('d_head')
        d_data=Department.objects.filter(d_name=n)
        if not d_data:
            Department.objects.create(d_name=n,d_head=h)
            return redirect('add_department')
        else:
            return redirect('add_department')
    
            
            
    return redirect('login')    

def add_employee(req):
    if 'admin_e' not in req.session:
        return redirect('admin_login')

    a_data = {
        'email': req.session['admin_e'],
        'name': req.session['admin_n']
    }

    deptdata = Employee.objects.all()
    dep=Department.objects.all()
        

    if req.method == "POST":
        name = req.POST['name']
        email = req.POST['email']
        contact = req.POST['contact']
        department = req.POST['dept']
        
        user=Employee.objects.filter(email=email)
        
        if user:
            messages.error(req,'email already exites here')
        
        else:
            Employee.objects.create(
            name=name,
            email=email,
            contact=contact,
            department=department
        )
                    
        
       
            send_mail(
            "django from here",
            f'email:{email}\n name:{name}\n contact use like password {contact}\n department:{department}\n',
        
            'parmarmuskan1362006@gmail.com',
            [email],
            fail_silently=False,
            )            
    
        
        

        return render(req, 'adminpanel.html', {
            'data': a_data,
            'add_employee': True,
            'deptdata': deptdata,
            'dep': dep})
        
    return render(req, 'adminpanel.html', {
        'data': a_data,
        'add_employee': True,
        'deptdata': deptdata,
        'dep':dep
    })

        
        
        
      
def all_departments(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        depdata=Department.objects.all()
        
        print(depdata.values())
        return render(req, 'adminpanel.html',{'all_department':True ,'depdata':depdata})
    
    return redirect('login')
    
    
    
def Employee_data(req):
    if req.method=='POST':
        n=req.POST.get('name')
        c=req.POST.get('contact')
        e=req.POST.get('email')
        d=req.POST.get('dept')      
        d_data=Employee.objects.filter(d_name=n)
        if not d_data:
            Employee.objects.create(name=n,contact=c,email=e,Dept=d)
            return redirect('add_employee')
        else:
             return redirect('add_employee')
    
    return redirect('login') 

def all_employees(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        data1=Employee.objects.all()
        print("Hello........")
        print(data1.values())
        return render(req, 'adminpanel.html',{'all_employees':True ,'data': data,'data1':data1})
    
    return redirect('login')

# forget password start form here -----------------------------------------------------------------------------------
def forget(req):
    return render(req,'forget.html')

def otp(req):
    if req.method=='POST':
        email=req.POST.get('email')
        otp_code=random.randint(111111,999999)
        req.session['email']=email  
        req.session['oyp']=otp_code
        send_mail(
            subject="Forget password",
            message=f'User Email OTP: {otp_code}',
            from_email='parmarmuskan1362006@gmail.com',  
            recipient_list=[email],
            fail_silently=False,
        )
        return render(req,'otp.html')
    
        
    return render(req,'otp.html')



def newpassword(req):
    if req.method=='POST':
        user_otp=req.POST.get('otp')
        store_otp=req.POST.get('otp')
        
        if str(user_otp)==str(store_otp):
            email=req.session.get('email')
            return render(req,'newpassword.html',{'email':email})
        
        else:
            return render(req, 'otp.html', {'error': 'Invalid OTP'})
        
    email = req.session.get('email')
    return render(req,'newpassword.html',{'email':email})



def newpass(req):
    if req.method=='POST':
        e = req.POST.get('email')
        p = req.POST.get('npass')
        cp = req.POST.get('cnpass')
        if p == cp:
            userdata = Employee.objects.get(email=e)
            userdata.contact=p
            userdata.save()
            messages.info(req,'Password reset successfully')
            return redirect('landing')
        else:
            messages.info(req,'Password and conform password not matched')
            return redirect('newpassword')


    
    
def userpanel(req):
    if 'user_id' in req.session:
        u_id=req.session.get('user_id')
        userdata=Employee.objects.get(id=u_id)
        data={
            'name':userdata.name,
            'email':userdata.email,
            'contact':userdata.contact,
            'department':userdata.department
        }
        return render(req,'userpanel.html',{'data':data})
        pass
    else:
        return redirect('login')
    
# userpanel start from here ---------------------------------------------------------

        
def message(req):
    if req.method=='POST':
        rec_email=req.POST.get('receiver')
        subject=req.POST.get('subject')
        message=req.POST.get('message')
        
        send_mail(
            subject={subject},
            message=f'{message} ',
            from_email="parmarmuskan1362006@gmail.com",  
            recipient_list=[rec_email],
            fail_silently=False,
        )
        return render(req,'message.html')
        
    return render(req,'message.html')    
    
    
def query(req):
    if 'user_id' in req.session:
        u_id = req.session.get('user_id')
        userdata = Employee.objects.get(id=u_id)

        data = {
            'name': userdata.name,
            'email': userdata.email,
            'contact': userdata.contact,
            'department': userdata.department
        }
    
        if req.method == 'POST':
            name = req.POST.get('name')
            email = req.POST.get('email')
            user_query = req.POST.get('query')
            department = req.POST.get('department')

            Query.objects.create(
                Name=name,
                Email=email,
                Query=user_query,
                Department=department,
            )

            return redirect('userpanel')
        all_department=Department.objects.all()
        return render(req, 'query.html', {'data': data,'all_dep':all_department})

def show_query(req):
    if 'user_id' in req.session:
        id = req.session.get('user_id')
        user = Employee.objects.get(id=id)
        user_query = Query.objects.filter(Email=user.email)

        return render(req, 'show_query.html', {'data': user_query})

    return redirect('login')

def emp_query(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        all_query=Query.objects.all() 
        return render(req, 'adminpanel.html',{'data': data,'emp_query':all_query})
    
    return redirect('login')

def replay_query(req,pk):
    if 'admin_e' in req.session:
        req.session['q_id']=pk
        return redirect('adminpanel')
    return render(req,'replay_query.html')

def rep_query(req):
    if 'admin_e' in req.session:
        data = {
            'email': req.session['admin_e'],
            'name': req.session['admin_n']
        }
        pk=req.session['q_id']
        q_data=Query.objects.get(id=pk)
        return render(req, 'replay_query.html',{'data': data,'data1':q_data})


def ad_reply(req,pk):
    if 'admin_e' in req.session:
        if req.method=='POST':
            ad=req.POST.get('admin_reply')
            print(ad)
            if ad: 
                old_data=Query.objects.get(id=pk)
                old_data.Admin_replay=ad
                old_data.Status='done'
                old_data.save()
                return redirect('emp_query')
    

    
=======
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages

# HOME PAGE
def home(request):
    return render(request, 'home.html')

# BASE PAGE
def base(request):
    return render(request, 'base.html')

# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')

# REGISTER
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please login.")
        return redirect('login')

    return render(request, 'register.html')

# SHOP
def shop(request):
    return render(request, 'shop.html')
>>>>>>> 4616c89fe65a1764b97130e2e395f2651edf5c30
