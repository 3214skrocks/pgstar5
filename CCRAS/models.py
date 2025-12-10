from django.contrib.auth.models import User
from django.core.validators import MaxLengthValidator, MinLengthValidator
from django.db import models
from uuid import uuid4

from django.contrib.sessions.models import Session
from django.conf import settings

from ckeditor.fields import RichTextField

from django.core.validators import MaxLengthValidator, EmailValidator,RegexValidator
from rest_framework.exceptions import ValidationError

# from multiselectfield import MultiSelectField

# create your model here.

# for state and district models here
class State_Study(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name


class State(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name


class District(models.Model):
    state = models.ForeignKey(State, null=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.name


class PG_Discipline(models.Model):
    PG_Discipline = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.PG_Discipline


class Name_Of_Department(models.Model):
    Course = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.Course


# For registration modelis here
class College(models.Model):
    # College_ID = models.PrimaryKey(User, null=True, blank=True, on_delete=models.CASCADE)

    # College_Name_Option = [('AIIMS', 'AIIMS'), ('JNU', 'JNU'), ('SBT', 'SBT'),('DU', 'DU'), ('IIT Delhi', 'IIT Delhi'), ('NIT Delhi', 'NIT Delhi') ]
    College_Name = models.CharField(max_length=500, blank=True, null=True)
    Institute_ID = models.CharField(max_length=500, blank=True, null=True)
    College_Address = models.CharField(max_length=100, blank=True, null=True)
    State = models.CharField(max_length=100, blank=True, null=True)
    City = models.CharField(max_length=100, blank=True, null=True)
    Pincode = models.CharField(max_length=100, blank=True, null=True)
    Phone_Number = models.CharField(max_length=100, blank=True, null=True)
    Updated_On = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False, )
    Remarks = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        # return  str(self.State) + str(' --- ') + str(self.College_Name)
        return str(self.College_Name)

    class Meta:
        ordering = ('State',)


class Registration(models.Model):
    Title_option = [('Mr', 'Mr'), ('Miss', 'Miss'), ('Mrs', 'Mrs')]
    # Username = models.CharField(max_length=100, blank=True, null=True)
    Email_ID = models.EmailField(max_length=100, blank=True,null=True, validators=[EmailValidator()])
    # Password = models.CharField(max_length=100, blank=True, null=True)
    # Re_Enter_Password = models.CharField(max_length=100, blank=True, null=True)
    First_name = models.CharField(max_length=100, blank=False, validators=[MaxLengthValidator(100)])
    Last_name = models.CharField(max_length=100, blank=False, validators=[MaxLengthValidator(100)])

    User_ID = models.OneToOneField(User, null=True, related_name='register_user', blank=True, on_delete=models.CASCADE)
    Date_Of_Birth = models.DateField(auto_now=False, null=True, auto_now_add=False,blank=False )
    Full_Name = models.CharField(max_length=100, blank=True, null=True, validators=[MaxLengthValidator(100)])

    State = models.ForeignKey(State, null=True, on_delete=models.CASCADE, verbose_name="Student Residence State")
    District = models.ForeignKey(District, null=True, on_delete=models.CASCADE)

    City = models.CharField(max_length=100, null=True,blank=False)
    Address_Line1 = models.CharField(max_length=500, null=True,blank=False,validators=[MaxLengthValidator(500)])
    Address_Line2 = models.CharField(max_length=500, blank=True, null=True, validators=[MaxLengthValidator(500)])
    Pincode = models.CharField(max_length=100, blank=False, null=True, validators=[RegexValidator(r'^[0-9]{6}$', message='Enter a valid 6-digit pincode.')])
    Name_Of_Department = models.CharField(max_length=200, blank=True, null=True, validators=[MaxLengthValidator(500)])
    # College_Name = models.CharField(max_length=100, blank=True, null=True)
    # College_Name_Option = [('AIIMS', 'AIIMS'), ('JNU', 'JNU'), ('SBT', 'SBT'),('DU', 'DU'), ('IIT Delhi', 'IIT Delhi'), ('NIT Delhi', 'NIT Delhi') ]
    College_Name = models.ForeignKey(College, null=True, blank=True, related_name='collegename',
                                     on_delete=models.CASCADE)
    Designation_Option = [('Professor', 'Professor'), ('Associate Professor', 'Associate Professor'), ('Associate/Reader', 'Associate/Reader'),('Assistant/Lecturer', 'Assistant/Lecturer')]
    Designation = models.CharField(max_length=100, blank=True, null=True, choices = Designation_Option)

    Gender_Option = [('Male', 'Male'), ('Female', 'Female'), ('others', 'others')]
    Gender = models.CharField(max_length=100, null=True, choices=Gender_Option)

    Nationality_Option = [('Indian', 'Indian'), ]
    Nationality = models.CharField(max_length=100, null=True, choices=Nationality_Option, default='Indian')
    Designation = models.CharField(max_length=100, blank=True, null=True, validators=[MaxLengthValidator(100)])
    Course_Details = models.CharField(max_length=200, blank=True, null=True, validators=[MaxLengthValidator(200)])
    Date_Of_Joining_Course = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False, )

    # Course_Option = [('BAMS', 'BAMS'), ('BioTechnology', 'BioTechnology'), ('BioInformatic', 'BioInformatic')]
    Course_Option = [('BAMS', 'BAMS')]
    Course = models.CharField(max_length=100, blank=True, null=True, choices=Course_Option)

    Years_Option = [('2nd', '2nd')]
    Years = models.CharField(max_length=100, blank=True, null=True, choices=Years_Option)

    #Role_Option = [('Student', 'Student'), ('Guide', 'Guide'), ]
    Role_Option = [('Student', 'Student'),('Guide', 'Guide')]
    Role = models.CharField(max_length=100, null=True, blank=True, choices=Role_Option)

    Correspondence_Sent_To_Option = [('Home', 'Home'), ('College', 'College'), ]
    Correspondence_Sent_To = models.CharField(max_length=100, blank=True, null=True,
                                              choices=Correspondence_Sent_To_Option)

    Ncism_Teachers_Code = models.CharField(max_length=100, blank=True, null=True)
    is_reviewer = models.BooleanField(default=False)
    Alterner_Email_id = models.CharField(max_length=100, blank=True, null=True)

    mobile = models.CharField(max_length=100, blank=True, null=True, validators=[RegexValidator(r'^\+?1?\d{9,15}$', message='Enter a valid phone number.')])
    Alternate_mobile = models.CharField(max_length=100, blank=True, null=True, validators=[RegexValidator(r'^\+?1?\d{9,15}$', message='Enter a valid phone number.')])
    Adhar_No = models.CharField(max_length=100, blank=True, null=True)
    identity_name = models.CharField(max_length=100, blank=True, null=True)
    upload_identity_proof = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Name_of_the_Affiliated_University = models.CharField(max_length=100, blank=True, null=True)
    Telephone_No = models.CharField(max_length=100, blank=True, null=True)
    OTP_Verified = models.BooleanField(default=False)
    email_confirmed = models.BooleanField(default=False)
    Date_Of_Joining = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False, )
    Type_Of_Faculty = models.CharField(max_length=100, blank=True, null=True)
    Updated_On = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False, )
    Student_study_state = models.ForeignKey(State_Study, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.First_name) + " " + str(self.Last_name) + "----" + str(self.Designation) + " " + str(self.College_Name)


class Guide_Info(models.Model):
    User_ID = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    # College_ID = models.PrimaryKey(User, null=True, blank=True, on_delete=models.CASCADE)
    Full_Name = models.CharField(max_length=100, blank=True, null=True)
    Designation = models.CharField(max_length=100, blank=True, null=True)
    Name_Of_Department = models.CharField(max_length=100, blank=True, null=True)
    Address_Line1 = models.CharField(max_length=100, blank=True, null=True)
    Address_Line2 = models.CharField(max_length=100, blank=True, null=True)
    College_Name = models.ForeignKey(College, null=True, blank=True, on_delete=models.CASCADE)

    State = models.ForeignKey(State, null=True, blank=True, on_delete=models.CASCADE)
    District = models.ForeignKey(District, null=True, blank=True, on_delete=models.CASCADE)

    City = models.CharField(max_length=100, blank=True, null=True)
    Pincode = models.CharField(max_length=100, blank=True, null=True)
    Mobile_Number = models.CharField(max_length=100, blank=True, null=True)
    Telephone_No = models.CharField(max_length=100, blank=True, null=True)
    # Nationality = models.CharField(max_length=100, blank=True, null=True)
    Nationality_Option = [('Indian', 'Indian'), ('Foreign', 'Foreign'), ]
    Nationality = models.CharField(max_length=100, blank=True, null=True, choices=Nationality_Option)
    # Gender = models.CharField(max_length=100, blank=True, null=True)
    Gender_Option = [('Male', 'Male'), ('Female', 'Female'), ('Transgender', 'Transgender')]
    Gender = models.CharField(max_length=100, blank=True, null=True, choices=Gender_Option)
    Email_id = models.CharField(max_length=100, blank=True, null=True)
    Updated_On = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False, )
    Remarks = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return str(self.Full_Name) + str(self.pk)


class Project_info(models.Model):
    User_ID = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    Guide_ID = models.ForeignKey(Registration, related_name="GUIDE_ID", null=True, on_delete=models.CASCADE, limit_choices_to={'Role': 'Guide'})
    Co_Guide1 = models.CharField(max_length=100, blank=True, null=True)
    Co_Guide2 = models.CharField(max_length=100, blank=True, null=True)
    Reviewer_ID1 = models.ForeignKey(Registration, related_name="Reviewer1_ID", null=True, blank=True, on_delete=models.CASCADE, limit_choices_to={'is_reviewer': True})
    Reviewer_ID2 = models.ForeignKey(Registration, related_name="Reviewer2_ID", null=True, blank=True, on_delete=models.CASCADE, limit_choices_to={'is_reviewer': True})
    Reviewer_ID3 = models.ForeignKey(Registration, related_name="Reviewer3_ID", null=True, blank=True, on_delete=models.CASCADE, limit_choices_to={'is_reviewer': True})
    Registration_ID = models.ForeignKey(Registration, related_name="Registration_ID", null=True, blank=True, on_delete=models.CASCADE)
    Application_Assertion_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Project_Synopsis = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    recommendation_letter = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Last_Qualifying_Exam_Marksheet = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Ethic_Communitee_Approval_IEC = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Ethic_Communitee_Approval_IAFC = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Any_other_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Informed_Concent_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Case_Study_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Student_Questionnare = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Objective = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Project_Title = models.CharField(max_length=200, null=True, verbose_name='Title', validators=[MaxLengthValidator(200)])
    Project_introduction = models.CharField(max_length=2100, null=True, blank=False, verbose_name='Introduction', validators=[MaxLengthValidator(2100)])
    Project_objective = models.CharField(max_length=700, null=True, blank=False, verbose_name='Objectives', validators=[MaxLengthValidator(700)])
    Project_methodology = models.CharField(max_length=5600, null=True, blank=False, verbose_name='Methodology', validators=[MaxLengthValidator(5600)])
    Project_implication = models.CharField(max_length=700, null=True, blank=False, verbose_name='Implications', validators=[MaxLengthValidator(700)])
    Project_reference = models.CharField(max_length=2100, null=True, blank=False, verbose_name='References', validators=[MaxLengthValidator(2100)])
    Research_Area_Option = [('Literary Research', 'Literary Research'), ('Clinical Research', 'Clinical Research'), ('Pharmacological', 'Pharmacological'), ('Fundamental Research', 'Fundamental Research'), ('Pharmaceutical research / Drug Standardization / Techno innovation', 'Pharmaceutical research / Drug Standardization / Techno innovation')]
    Research_Area = models.CharField(max_length=100, null=True, choices=Research_Area_Option)
    PG_Discipline = models.ForeignKey(PG_Discipline, null=True, on_delete=models.CASCADE)
    yes_no = [('Yes', 'Yes'), ('No', 'No')]
    Name_Of_Department = models.ForeignKey(Name_Of_Department, null=True, on_delete=models.CASCADE)
    Total_Marks = models.IntegerField(blank=True, null=True, default=0)
    final_submit = models.CharField(max_length=100, null=True, blank=True, default='No', choices=yes_no)
    Date_Created = models.DateField(auto_now_add=True, null=True, blank=True)
    Updated_On = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False)
    Remarks = models.CharField(max_length=100, blank=True, null=True)
    College_Name = models.ForeignKey(College, null=True, blank=True, on_delete=models.CASCADE)
    unique_id = models.CharField(max_length=500, blank=True, null=True, validators=[MaxLengthValidator(100)])
    uniqueId = models.CharField(null=True, blank=True, max_length=500)
    marks = models.IntegerField(blank=True, null=True, default=0)
    Reviewer_Assigned_Date = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False)
    Review_Date = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False)
    Total_Marks_review = models.IntegerField(blank=True, null=True)
    required_demand = models.IntegerField(default=0,blank=True)
    INSTITUTIONAL_CHOICES = [('yes', 'Yes'), ('no', 'No')]
    institutional_support = models.CharField(max_length=3,blank=True, choices=INSTITUTIONAL_CHOICES, default='no')
    additional_support_value = models.IntegerField(default=0,blank=True)
    total_demand = models.IntegerField(default=0, blank=True)  # New field to store total demand
    Date_of_approval_of_synopsis_from_the_university = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False)
    Proof_of_synopsis_approval = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Approved_synopsis_from_the_university = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')

    def __str__(self):
        return str(self.pk)

    def save(self, *args, **kwargs):
        if self.uniqueId is None:
            self.uniqueId = str(uuid4())
        if not self.pk and self.Guide_ID:
            guide_project_count = Project_info.objects.filter(Guide_ID=self.Guide_ID).count()
            if guide_project_count >= 2:
                raise ValidationError('Subsequent proposal submissions are not allowed as two projects are already registered under this Guide ID. Multiple registrations by the same student are not entertained.')
        super(Project_info, self).save(*args, **kwargs)
        self.unique_id = str('STAR 03/') + str(self.Registration_ID.id) + str('/') + str(self.pk)
        super(Project_info, self).save(*args, **kwargs)


class Project_info1(models.Model):
    User_ID = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    Guide_ID = models.ForeignKey(
        Registration, related_name="GUIDE_ID_1", null=True, on_delete=models.CASCADE,
        limit_choices_to={'Role': 'Guide'}
    )
    Co_Guide1 = models.CharField(max_length=100, blank=True, null=True)
    Co_Guide2 = models.CharField(max_length=100, blank=True, null=True)
    Reviewer_ID1 = models.ForeignKey(
        Registration, related_name="Reviewer1_ID_1", null=True, blank=True, on_delete=models.CASCADE,
        limit_choices_to={'is_reviewer': True}
    )
    Reviewer_ID2 = models.ForeignKey(
        Registration, related_name="Reviewer2_ID_1", null=True, blank=True, on_delete=models.CASCADE,
        limit_choices_to={'is_reviewer': True}
    )
    Reviewer_ID3 = models.ForeignKey(
        Registration, related_name="Reviewer3_ID_1", null=True, blank=True, on_delete=models.CASCADE,
        limit_choices_to={'is_reviewer': True}
    )
    Registration_ID = models.ForeignKey(
        Registration, related_name="Registration_ID_1", null=True, blank=True, on_delete=models.CASCADE
    )
    Application_Assertion_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Project_Synopsis = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    recommendation_letter = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Last_Qualifying_Exam_Marksheet = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Ethic_Communitee_Approval_IEC = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Ethic_Communitee_Approval_IAFC = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Any_other_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Informed_Concent_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Case_Study_Form = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Student_Questionnare = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Objective = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Project_Title = models.TextField(null=True, verbose_name='Title')
    Project_introduction = models.CharField(max_length=2100, null=True, blank=False, verbose_name='Introduction', validators=[MaxLengthValidator(2100)])
    Project_objective = models.CharField(max_length=700, null=True, blank=False, verbose_name='Objectives', validators=[MaxLengthValidator(700)])
    Project_methodology = models.CharField(max_length=5600, null=True, blank=False, verbose_name='Methodology', validators=[MaxLengthValidator(5600)])
    Project_implication = models.CharField(max_length=700, null=True, blank=False, verbose_name='Implications', validators=[MaxLengthValidator(700)])
    Project_reference = models.CharField(max_length=2100, null=True, blank=False, verbose_name='References', validators=[MaxLengthValidator(2100)])
    Research_Area_Option = [
        ('Literary Research', 'Literary Research'), ('Clinical Research', 'Clinical Research'), 
        ('Pharmacological', 'Pharmacological'), ('Fundamental Research', 'Fundamental Research'), 
        ('Pharmaceutical research / Drug Standardization / Techno innovation', 'Pharmaceutical research / Drug Standardization / Techno innovation')
    ]
    Research_Area = models.CharField(max_length=100, null=True, choices=Research_Area_Option)
    PG_Discipline = models.ForeignKey('PG_Discipline', null=True, on_delete=models.CASCADE)
    yes_no = [('Yes', 'Yes'), ('No', 'No')]
    Name_Of_Department = models.ForeignKey('Name_Of_Department', null=True, on_delete=models.CASCADE)
    Total_Marks = models.IntegerField(blank=True, null=True, default=0)
    final_submit = models.CharField(max_length=100, null=True, blank=True, default='No', choices=yes_no)
    Date_Created = models.DateField(auto_now_add=True, null=True, blank=True)
    Updated_On = models.DateField(null=True, blank=True, auto_now_add=False)
    Remarks = models.CharField(max_length=100, blank=True, null=True)
    College_Name = models.ForeignKey('College', null=True, blank=True, on_delete=models.CASCADE)
    unique_id = models.CharField(max_length=500, blank=True, null=True, validators=[MaxLengthValidator(100)])
    uniqueId = models.CharField(null=True, blank=True, max_length=500)
    marks = models.IntegerField(blank=True, null=True, default=0)
    Reviewer_Assigned_Date = models.DateField(null=True, blank=True, auto_now_add=False)
    Email_ID1 = models.CharField(max_length=100, blank=True, null=True)
    Email_ID2 = models.CharField(max_length=100, blank=True, null=True)
    Email_ID3 = models.CharField(max_length=100, blank=True, null=True)
    Review_Date = models.DateField(blank=True, null=True, auto_now_add=False)
    Total_Marks_review = models.IntegerField(blank=True, null=True)
    required_demand = models.IntegerField(default=0, blank=True)
    INSTITUTIONAL_CHOICES = [('yes', 'Yes'), ('no', 'No')]
    institutional_support = models.CharField(max_length=3, blank=True, choices=INSTITUTIONAL_CHOICES, default='no')
    additional_support_value = models.IntegerField(default=0, blank=True)
    total_demand = models.IntegerField(default=0, blank=True)  # New field to store total demand
    Date_of_approval_of_synopsis_from_the_university = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False)
    Proof_of_synopsis_approval = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')
    Approved_synopsis_from_the_university = models.FileField(null=True, blank=True, upload_to='uploads/%Y/%m/%d/')

    def __str__(self):
        return str(self.pk)

    def save(self, *args, **kwargs):
        if self.uniqueId is None:
            self.uniqueId = str(uuid4())
        
        # Check if the guide already has two projects
        if not self.pk and self.Guide_ID:
            guide_project_count = Project_info1.objects.filter(Guide_ID=self.Guide_ID).count()
            if guide_project_count >= 2:
                raise ValidationError('Subsequent proposal submissions are not allowed as two projects are already registered under this Guide ID. Multiple registrations by the same student are not entertained.')

        super(Project_info1, self).save(*args, **kwargs)
        
        # Generate unique_id if it doesn't exist
        if not self.unique_id:
            self.unique_id = f'STAR03/{self.Registration_ID.id}/{self.pk}'
            super(Project_info1, self).save(*args, **kwargs)


class Review_Project_Score1(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    Reviewer = models.ForeignKey(Registration, related_name="Reviewer_ID1", null=True, blank=True, on_delete=models.CASCADE)
    project = models.ForeignKey(Project_info1, related_name="project_ID1", null=True, blank=True, on_delete=models.CASCADE)

    Declaration_Option = (
        (True, 'Yes'),
        (False, 'No'),
    )
    Declaration = models.BooleanField(
        choices=Declaration_Option,
        default=False,
        verbose_name="Consent",
        help_text="Select whether you accept consent.",
    )

    # Scores
    Objectives = models.FloatField(blank=True, null=True)
    Procedures_Method_of_data_collection = models.FloatField(blank=True, null=True)
    Appropriateness_of_Study_Design = models.FloatField(blank=True, null=True)
    Assessment_tools = models.FloatField(blank=True, null=True)
    Appropriateness_of_methods_of_data_analysis = models.FloatField(blank=True, null=True)
    Novelty_of_ideas = models.FloatField(blank=True, null=True)
    New_approach_in_existing_concepts = models.FloatField(blank=True, null=True)
    Formulation_of_problem_and_hypotheses = models.FloatField(blank=True, null=True)
    Significance_of_research_question = models.FloatField(blank=True, null=True)
    Relevance_in_terms_of_Translational_value = models.FloatField(blank=True, null=True)
    Appropriateness_of_timeline = models.FloatField(blank=True, null=True)
    Achievability_of_Objectives = models.FloatField(blank=True, null=True)

    # Total marks field
    Total_Marks_review = models.FloatField(blank=True, null=True)

    Remarks = RichTextField(blank=False, null=True)
    Date_Created = models.DateField(auto_now_add=True, null=True, blank=True)
    Updated_On = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False)
    Reviewer_Assigned_Date = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False)
    Review_Date = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False)
    
    def save(self, *args, **kwargs):
        if self.Total_Marks_review is not None:
            self.Total_Marks_review = round(self.Total_Marks_review, 2)
        super(Review_Project_Score1, self).save(*args, **kwargs)

    def __str__(self):
        return str(self.user)



class Review_Project_Score(models.Model):
    # Spark_ID = models.PrimaryKey(User, null=True, blank=True, on_delete=models.CASCADE)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    Reviewer = models.ForeignKey(Registration, related_name="Reviewer_ID", null=True, blank=True,
                                 on_delete=models.CASCADE)



    project = models.ForeignKey(Project_info, related_name="project_ID", null=True, blank=True,
                                on_delete=models.CASCADE)

    Declaration_Option =  (

        (True, 'Yes'),
        (False, 'No'),
    )
    Declaration = models.BooleanField(
        choices=Declaration_Option,
        default=False,
        verbose_name="Consent",
        help_text="Select whether You accept consent .",
    )
    Novelity = models.IntegerField(blank=True, null=True)
    Relevance_and_Feasibility = models.IntegerField(blank=True, null=True)
    Research_Plan = models.IntegerField(blank=True, null=True)

    Total_Marks_review = models.IntegerField(blank=True, null=True)
    Remarks = RichTextField(blank=True, null=True)
    Date_Created = models.DateField(auto_now_add=True, null=True, blank=True)
    Updated_On = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False, )
    Reviewer_Assigned_Date = models.DateField(auto_now=False, null=True, blank=True, auto_now_add=False, )
    Review_Date = models.DateField(auto_now=False, blank=True, null=True, auto_now_add=False, )

   

    def __str__(self):
        return str(self.user)


    # class College_Name(models.Model):


## College_Name = models.CharField(max_length=100, blank=True, null=True,choices=College_Name_Option)


# class College_Name(models.Model):
# College_Name = models.CharField(max_length=100, blank=True, null=True)

# def __str__(self):
# S   return self.College_Name


class Course(models.Model):
    Course = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.Course


class UserSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    session = models.OneToOneField(Session, on_delete=models.CASCADE)


class Bank_Details(models.Model):
    # Spark_ID = models.PrimaryKey(User, null=True, blank=True, on_delete=models.CASCADE)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)

    Name = models.CharField(max_length=100, blank=False, null=True)
    institute_Name = models.CharField(max_length=100, blank=False, null=True)
    Bank_Name = models.CharField(max_length=100, blank=False, null=True)
    Account_No = models.CharField(max_length=100, blank=False, null=True)
    Ifsc_Code = models.CharField(max_length=100, blank=False, null=True)
    # Micr_Code = models.CharField(max_length=100, blank=False, null=True)
    Branch_Name = models.CharField(max_length=100, blank=False, null=True)
    Address = models.CharField(max_length=100, blank=False, null=True)
    Account_Type = models.CharField(max_length=100, blank=False, null=True)
    Phone_Number = models.CharField(max_length=100, blank=False, null=True)
    Upload_annexture = models.FileField(null=True, blank=True, upload_to='uploads/report/%Y/%m/%d/')

    def __str__(self):
        return str(self.pk)


class Report_details(models.Model):
    Spark_ID = models.CharField(max_length=100, blank=True, null=True)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)

    Student_Name = models.CharField(max_length=100, blank=True, null=True)
    Email = models.CharField(max_length=100, blank=True, null=True)
    Contact_No = models.CharField(max_length=100, blank=True, null=True)
    Project_Title = models.CharField(max_length=100, blank=True, null=True)
    Institute_Name = models.CharField(max_length=100, blank=True, null=True)
    Guide_Name = models.CharField(max_length=100, blank=True, null=True)
    Monthly_Progress_Report1 = models.FileField(null=True, blank=True, upload_to='uploads/report/%Y/%m/%d/')
    Monthly_Progress_Report2 = models.FileField(null=True, blank=True, upload_to='uploads/report/%Y/%m/%d/')
    Final_Project_Report = models.FileField(null=True, blank=True, upload_to='uploads/report/%Y/%m/%d/')
    Decleration = models.BooleanField(default=False)

    def __str__(self):
        return str(self.pk)
