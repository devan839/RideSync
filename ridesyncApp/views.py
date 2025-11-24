from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from ridesyncApp.forms import *
from ridesyncApp.models import *

# Create your views here.

class LoginPage(View):
    def get(self, request):
        return render(request, "login.html")
    def post(self,request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            obj = Logintable.objects.get(username=username, password=password)
            request. session['user_id'] = obj.id
            if obj.usertype == 'admin':
                 return HttpResponse(''' <script>alert("Login successful");window.location='home'</script>''')
            else:
                 return HttpResponse('''<script>alert("Login unsuccessful");window.location='/'</script›''') # type: ignore
        except Logintable.DoesNotExist:
            return HttpResponse('''<script>alert("Invalid credentials");window.location='/'</script>''')

            

            
class ManageBus(View):
    def get(self, request):
       obj = Bustable.objects.all()
       return render(request,"Managebuses.html",{'managebus':obj})

class AddBus(View):
  
    def post(self,request):
        Bus_obj = Bustable()
        bus_no = request.POST.get('bus_no')
        bus_name = request.POST.get('bus_name')        
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')
        source = request.POST.get('source')        
        destination = request.POST.get('destination')         
        arrival = request.POST.get('arrival')        
        departure = request.POST.get('departure')        
        status = request.POST.get('status')
        Bus_obj.bus_no = bus_no
        Bus_obj.bus_name = bus_name        
        Bus_obj.latitude = latitude
        Bus_obj.longitude = longitude        
        Bus_obj.source = source         
        Bus_obj.destination = destination         
        Bus_obj.arrival = arrival
        Bus_obj.departure = departure         
        Bus_obj.status = status
        Bus_obj.save()
        return redirect('ManageBus')
    
class EditBus(View):
    def get(self, request,id):
        c = Bustable.objects.get(id =id)
        return render(request,"editbuss.html",{'editbus':c})
    def post(self,request,id):
        c  = Bustable.objects.get(id = id)
        form  = BusForm(request.POST,instance=c)
        if form.is_valid():
            form.save()
            return HttpResponse('''<script>alert('Bus Updated Succesfully!');window.location = '/ManageBus'</script>''')
        return render(request,'Managebuses.html',{'editbus':c,'form':form})    
    
class Complaint(View):
    def get(self, request):
        obj = Complainttable.objects.all()
        return render(request,"Complaint.html",{'complaint':obj})
    
class Replay(View):
    def post(self,request,id):
        Complaint = Complainttable.objects.get(id = id)
        replay_text = request.POST.get('replay')
        Complaint.replay = replay_text
        Complaint.save()
        # C = Complainttable.objects.all()
        return redirect('Complaint')
class ViewFeedback(View):
    def get(self, request):
        obj = Feedbacktable.objects.all() 
        return render(request,"ViewFeedback.html",{'feedback':obj})
class ViewUser(View):
    def get(self, request):
        obj = Usertable.objects.all()
        return render(request,"ViewUser.html",{'users':obj})
class home(View):
    def get(self, request):
        return render(request,"home.html")
class DeleteBus(View):
    def get(self,request,id):
        c = Bustable.objects.get(id = id)
        c.delete()
        return redirect("ManageBus")

