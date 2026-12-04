from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import UserCreationForm
from django.forms import DateInput
from django.forms import ModelForm
from django.forms import Textarea
from django.forms import RadioSelect, DateTimeInput
from .models import *
from django.forms import RadioSelect, DateTimeInput, NumberInput, Select
from django.forms import SelectMultiple, TextInput, Select, DateInput, CheckboxSelectMultiple, RadioSelect, CheckboxInput, Textarea

from .models import *
from .models import *
from django import forms
from captcha.fields import CaptchaField

from ckeditor.widgets import CKEditorWidget
from django_recaptcha.fields import ReCaptchaField
from django import forms
from django.forms import ModelForm, Textarea, DateInput, Select
from django.core.exceptions import ValidationError
import re
from .models import Registration
from django.forms.widgets import (
    Textarea,
    Select,
    DateInput,
    SelectDateWidget
)
import datetime


class ChangepasswordForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['password1', 'password2']



class RegistrationForm(ModelForm):

    mobile = forms.CharField(
        min_length=10,
        max_length=16,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control required1',
            'minlength': '10',
            'maxlength': '16',
            'pattern': '[0-9]+',
            'title': 'Enter 10 to 16 digit mobile number'
        })
    )

    Alternate_mobile = forms.CharField(
        min_length=10,
        max_length=16,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'minlength': '10',
            'maxlength': '16',
            'pattern': '[0-9]+',
            'title': 'Enter 10 to 16 digit number'
        })
    )

    

    Ncism_Teachers_Code = forms.CharField(
        required=False,
        max_length=10,   #  form level limit
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'pattern': '^[A-Za-z0-9]{1,10}$',
            'title': 'Enter up to 10 characters (letters and numbers only). Example: ABCD12',
            'placeholder': 'Example: ABCD12'
        })
    )

    def clean_Ncism_Teachers_Code(self):
        code = self.cleaned_data.get('Ncism_Teachers_Code')
 # allow empty
        if not code:
            return code

        # allow only alphanumeric, max 10
        if not re.match(r'^[A-Za-z0-9]{1,10}$', code):
            raise ValidationError(
                "NCISM Teacher Code must be alphanumeric and up to 10 characters only (e.g., ABCD12)."
            )

        return code


    DESIGNATION_CHOICES = [
        ('Professor', 'Professor'),
        ('Assistant Professor/Lecturer', 'Assistant Professor/Lecturer'),
        ('Associate Professor/Reader', 'Associate Professor/Reader'),
        ('Additional Professor', 'Additional Professor'),
         ('Research Officer','Research Officer'),
        ('Other','Other'),
    ]

    Designation = forms.ChoiceField(
        choices=DESIGNATION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Registration
        fields = '__all__'
        widgets = {
            'address': Textarea(
                attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'max length 500..'}),

            'Date_Of_Joining_Course': DateInput(attrs={'type': 'date'}),

            # ✔ FIXED: Date_Of_Birth now SelectDateWidget (NOT type="date")
            'Date_Of_Birth': SelectDateWidget(
                years=range(1950, datetime.date.today().year + 1),
            ),

            'College_Name': Select(
                attrs={'class': 'form-control select2', 'style': 'width:100%'}),
        }


class Update_profile_Form(ModelForm):
    class Meta:
        model = Registration
        fields = ['First_name', 'Last_name', 'Date_Of_Birth', 'State', 'District', 'Gender', 'City', 'Address_Line1',
                  'Address_Line2', 'Pincode', 'Gender', 'Nationality', 'Role',
                  'Name_Of_Department', 'College_Name', 'Designation', 'Course_Details', 'Date_Of_Joining_Course',
                  'Course', 'Years', 'Correspondence_Sent_To',
                  'Ncism_Teachers_Code', 'Alterner_Email_id', 'mobile', 'Telephone_No', 'Date_Of_Joining', ]
        exclude = ['Email_ID', 'User_ID', 'Full_Name', 'Type_Of_Faculty', 'is_reviewer', 'OTP_Verified',
                   'email_confirmed', 'Updated_On', ]
        widgets = {
            'address': Textarea(
                attrs={'class': 'form-control', 'rows': '2', 'cols': '50', 'placeholder': 'max length 500..'}),
            'Date_Of_Joining': DateInput(attrs={'type': 'date'}),
            'Date_Of_Joining_Course': DateInput(attrs={'type': 'date'}),
            'Date_Of_Birth': DateInput(attrs={'type': 'date'}),

        }


class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class ChangepasswordForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['password1', 'password2']


class CollegeForm(ModelForm):
    class Meta:
        model = College
        fields = '__all__'
        widgets = {

        }


class ProjectForm(ModelForm):
    class Meta:
        model = Project_info
        fields = '__all__'
        widgets = {

            'date': DateInput(attrs={'type': 'date'}),
            'Project_Title': Textarea(attrs={'class': 'form-control', 'rows': '2', 'cols': '50',
                                             'placeholder': 'Title upto 50 words..'}),
            'Project_introduction': Textarea(attrs={'class': 'form-control', 'rows': '4', 'cols': '50',
                                                    'placeholder': 'introduction upto 300 words..'}),
            'Project_objective': Textarea(attrs={'class': 'form-control', 'rows': '3', 'cols': '50',
                                                 'placeholder': 'objectives upto 100 words..'}),
            'Project_methodology': Textarea(attrs={'class': 'form-control', 'rows': '5', 'cols': '50',
                                                   'placeholder': 'methodology upto 800 words..'}),
            'Project_implication': Textarea(attrs={'class': 'form-control', 'rows': '3', 'cols': '50',
                                                   'placeholder': 'Relevance & Anticipated Outcomes upto 100 words..'}),
            'Project_reference': Textarea(attrs={'class': 'form-control', 'rows': '4', 'cols': '50',
                                                 'placeholder': 'Bibliography upto 300 words..'}),

        }

        fields = ['Date_of_approval_of_synopsis_from_the_university','Proof_of_synopsis_approval','Approved_synopsis_from_the_university']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['Date_of_approval_of_synopsis_from_the_university'].widget.attrs.update({'id': 'id_Date_of_approval_of_synopsis_from_the_university'})



class ProjectForm1(ModelForm):
    class Meta:
        model = Project_info1
        fields = '__all__'
        widgets = {

            'date': DateInput(attrs={'type': 'date'}),
            'Project_Title': Textarea(attrs={'class': 'form-control', 'rows': '2', 'cols': '50'}),
            'Project_introduction': Textarea(attrs={'class': 'form-control', 'rows': '4', 'cols': '50',
                                                    'placeholder': 'introduction upto 300 words..'}),
            'Project_objective': Textarea(attrs={'class': 'form-control', 'rows': '3', 'cols': '50',
                                                 'placeholder': 'objectives upto 100 words..'}),
            'Project_methodology': Textarea(attrs={'class': 'form-control', 'rows': '5', 'cols': '50',
                                                   'placeholder': 'methodology upto 800 words..'}),
            'Project_implication': Textarea(attrs={'class': 'form-control', 'rows': '3', 'cols': '50',
                                                   'placeholder': 'Relevance & Anticipated Outcomes upto 100 words..'}),
            'Project_reference': Textarea(attrs={'class': 'form-control', 'rows': '4', 'cols': '50',
                                                 'placeholder': 'Bibliography upto 300 words..'}),

        }

class GuideForm(ModelForm):
    class Meta:
        model = Guide_Info
        fields = '__all__'
        widgets = {

            'date': DateInput(attrs={'type': 'date'}),

        }


class ReviewerForm(ModelForm):
    class Meta:
        model = Registration
        fields = '__all__'
        # fields = ['Marks','Remarks']
        widgets = {

            'date': DateInput(attrs={'type': 'date'}),
            # 'Reviewer_Assigned_Date': DateInput(attrs={'type': 'date'}),

        }


class AssignReviewerForm(ModelForm):
    class Meta:
        model = Project_info1
        fields = ['Reviewer_ID1', 'Reviewer_ID2', 'Reviewer_ID3', 'Reviewer_Assigned_Date', 'Email_ID1', 'Email_ID2','Email_ID3']
        exclude = '__all__'
        widgets = {
            'Reviewer_Assigned_Date': DateInput(attrs={'type': 'date'}),
            'Review_Date': DateInput(attrs={'type': 'date'}),
            'Email_ID1': forms.EmailInput(attrs={'type': 'email'}),
            'Email_ID2': forms.EmailInput(attrs={'type': 'email'}),
            'Email_ID3': forms.EmailInput(attrs={'type': 'email'}),
        }


class Review_MarksForm1(forms.ModelForm):
    class Meta:
        model = Review_Project_Score1
        fields = [
            'Objectives',
            'Procedures_Method_of_data_collection',
            'Appropriateness_of_Study_Design',
            'Assessment_tools',
            'Appropriateness_of_methods_of_data_analysis',
            'Novelty_of_ideas',
            'New_approach_in_existing_concepts',
            'Formulation_of_problem_and_hypotheses',
            'Significance_of_research_question',
            'Relevance_in_terms_of_Translational_value',
            'Appropriateness_of_timeline',
            'Achievability_of_Objectives',
            'Total_Marks_review',
            'Remarks',
            'Review_Date'
        ]
        widgets = {
            'Remarks': forms.Textarea(attrs={'rows': 4}),
            'Review_Date': forms.DateInput(attrs={'type': 'date'}),
            'Total_Marks_review': forms.NumberInput(attrs={'readonly': 'readonly', 'id': 'id_Total_Marks_review'}),
        }
        
class MarksForm(ModelForm):
    class Meta:
        model = Project_info
        fields = ['Total_Marks', 'Remarks']
        exclude = '__all__'


class Review_MarksForm(ModelForm):
    Remarks = forms.CharField(widget=CKEditorWidget())

    class Meta:
        model = Review_Project_Score
        fields = '__all__'

        # fields = ['Novelity', 'Relevance_and_Feasibility', 'Research_Plan', 'Total_Marks_review', 'Remarks', 'Review_Date']

        widgets = {
            'Review_Date': DateInput(attrs={'type': 'date'}),


        }


class MyForm(forms.Form):
    captcha = ReCaptchaField()


class Bank_DetailsForm(ModelForm):
    class Meta:
        model = Bank_Details
        fields = '__all__'


class Report_DetailsForm(ModelForm):
    # Declaration = forms.BooleanField()
    Declaration = forms.BooleanField(label='My Checkbox')

    class Meta:
        model = Report_details

        # fields = ('file',)

        # file = forms.FileField(widget=forms.ClearableFileInput(attrs={'multiple': True}))
        fields = '__all__'



