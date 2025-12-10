from django.contrib import admin
admin.site.site_header = 'PG-STAR Administration'
from import_export.admin import ImportExportModelAdmin
from import_export import resources
from import_export.admin import ExportMixin


# Register your models here.
from .models import *


class DistrictAdmin(ImportExportModelAdmin):
    pass


class StateAdmin(ImportExportModelAdmin):
    pass


class CollegeAdmin(ImportExportModelAdmin):
    pass


class PG_DisciplineAdmin(ImportExportModelAdmin):
    pass



class Registration1Admin(admin.ModelAdmin):
    list_display = ('id', 'First_name', 'User_ID', 'Designation', 'Role', 'is_reviewer')


class RegistrationAdmin(ImportExportModelAdmin,Registration1Admin):
    pass


class Project_infoAdmin1(admin.ModelAdmin):
    list_display = ('id', 'User_ID', 'Guide_ID', 'Reviewer_ID1', 'Reviewer_ID2', 'Reviewer_ID3','Registration_ID','unique_id')

class Project_infoAdmin(ImportExportModelAdmin,Project_infoAdmin1):
    pass


class Review_Project_ScoreAdmin(ImportExportModelAdmin):
    pass


class Name_Of_DepartmentAdmin(ImportExportModelAdmin):
    pass

class State_StudyAdmin(ImportExportModelAdmin):
    pass



class Report_detailsAdmin(ImportExportModelAdmin):
    pass

class Bank_DetailsAdmin(ImportExportModelAdmin):
    list_display = ('institute_Name', 'Account_No')

class projectinfoadmin(ImportExportModelAdmin, admin.ModelAdmin):
    list_display = ('id', 'User_ID', 'Guide_ID', 'Reviewer_ID1', 'Reviewer_ID2', 'Reviewer_ID3', 'Registration_ID', 'unique_id')

    
class Review_Project_Score1_Admin(ImportExportModelAdmin):
    list_display = ('id', 'Reviewer', 'project', 'Total_Marks_review')
    pass

admin.site.register(Review_Project_Score1, Review_Project_Score1_Admin)



# Define resource for import/export functionality
class ProjectInfo1Resource(resources.ModelResource):
    class Meta:
        model = Project_info1
        fields = (
            'unique_id', 
            'Registration_ID__identity_name',
            'Registration_ID__First_name', 
            'Registration_ID__Last_name', 
            'Registration_ID__mobile',
            'Registration_ID__Email_ID',
            'Registration_ID__College_Name__College_Name',  # Fetch actual College Name
            'Project_Title', 
            'Research_Area',
            'PG_Discipline',
            'Guide_ID__First_name',  # Guide First Name
            'Guide_ID__Last_name',   # Guide Last Name
        )
        export_order = fields  # Keep the same order

# Define ModelAdmin for Django Admin
class ProjectInfo1Admin(ExportMixin, admin.ModelAdmin):
    resource_class = ProjectInfo1Resource  # Attach import/export resource

    list_display = (
        'unique_id',
        'get_Adhar_No', 
        'get_first_name', 
        'get_last_name',
        'get_mobile', 
        'get_email_id', 
        'get_college_name',  # Display College Name instead of ID
        'Project_Title', 
        'Research_Area',
        'PG_Discipline',
        'get_guide_name',  # Display Guide Name instead of ID
        'Date_Created'
    )

    # Custom method to get First Name
    def get_first_name(self, obj):
        return obj.Registration_ID.First_name if obj.Registration_ID else "N/A"
    get_first_name.short_description = 'First Name'

    # Custom method to get Last Name
    def get_last_name(self, obj):
        return obj.Registration_ID.Last_name if obj.Registration_ID else "N/A"
    get_last_name.short_description = 'Last Name'

    # Custom method to get Mobile Number
    def get_mobile(self, obj):
        return obj.Registration_ID.mobile if obj.Registration_ID else "N/A"
    get_mobile.short_description = 'Mobile'

    # Custom method to get Aadhar Number
    def get_Adhar_No(self, obj):
        return obj.Registration_ID.identity_name if obj.Registration_ID else "N/A"
    get_Adhar_No.short_description = 'Aadhar No'

    # Custom method to get Email ID
    def get_email_id(self, obj):
        return obj.Registration_ID.Email_ID if obj.Registration_ID else "N/A"
    get_email_id.short_description = 'Email ID'

    # ✅ Custom method to get College Name instead of ID
    def get_college_name(self, obj):
        return obj.Registration_ID.College_Name.College_Name if obj.Registration_ID and obj.Registration_ID.College_Name else "N/A"
    get_college_name.short_description = 'College Name'

    # Custom method to get Guide Full Name instead of ID
    def get_guide_name(self, obj):
        if obj.Guide_ID:
            return f"{obj.Guide_ID.First_name} {obj.Guide_ID.Last_name}"
        return "N/A"
    get_guide_name.short_description = 'Guide Name'

# Register the model with Django Admin
admin.site.register(Project_info1, ProjectInfo1Admin)

# admin.site.register(State_Study, State_StudyAdmin)
admin.site.register(Registration, RegistrationAdmin)
admin.site.register(College, CollegeAdmin)
admin.site.register(Project_info, Project_infoAdmin)
admin.site.register(Guide_Info)
admin.site.register(State, StateAdmin)
admin.site.register(District, DistrictAdmin)
admin.site.register(Course)
admin.site.register(Review_Project_Score, Review_Project_ScoreAdmin)
admin.site.register(PG_Discipline, PG_DisciplineAdmin)
admin.site.register(Name_Of_Department, Name_Of_DepartmentAdmin)
admin.site.register(State_Study, State_StudyAdmin)
# admin.site.register(College_Name)
#admin.site.register(Project_info1,projectinfoadmin)
admin.site.register(Bank_Details, Bank_DetailsAdmin)
admin.site.register(Report_details, Report_detailsAdmin)
