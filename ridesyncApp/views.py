from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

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
        return render(request,"Managebuses.html")    
class AddBus(View):
    def get(self, request):
        return render(request,"Addbus.html")
class EditBus(View):
    def get(self, request):
        return render(request,"editbuss.html")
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
class RemoveUser(View):
    def get(self, request):
        obj = Usertable.objects.all()
        return render(request,"RemoveUser.html",{'users':obj})
class home(View):
    def get(self, request):
        return render(request,"home.html")


