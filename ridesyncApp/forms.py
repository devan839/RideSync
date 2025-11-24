from django.forms import ModelForm

from ridesyncApp.models import *


class BusForm(ModelForm):
    class Meta:
        model  = Bustable
        fields  = '__all__'

class UserForm(ModelForm):
    class Meta:
        model  = Usertable
        fields  = '__all__'

class ComplaintForm(ModelForm):
    class Meta:
        model  = Complainttable
        fields  = '__all__'

class FeedbackForm(ModelForm):
    class Meta:
        model  = Feedbacktable
        fields  = '__all__'

class VehicleForm(ModelForm):
    class Meta:
        model  = Vehicletable
        fields  = '__all__'

class BookingForm(ModelForm):
    class Meta:
        model  = Bookingtable
        fields  = '__all__'

class LiftForm(ModelForm):
    class Meta:
        model  = Lifttable
        fields  = '__all__'

class RatingForm(ModelForm):
    class Meta:
        model  = Ratingtable
        fields  = '__all__'       