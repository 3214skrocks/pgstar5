from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import Group
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.db.models import Q
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.shortcuts import redirect
from django.shortcuts import render, reverse
from django.template.loader import render_to_string
from django.urls import reverse_lazy
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.views.generic import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.edit import DeleteView
from django.template import RequestContext
from django.views.generic.edit import UpdateView
from django.contrib.sessions.models import Session
from django.contrib.auth import user_logged_in
from django.dispatch.dispatcher import receiver
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from django.contrib import messages
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail

from .forms import *
from .tokens import account_activation_token
from django.contrib.auth import views as auth_views
from django.shortcuts import render, get_object_or_404
import openpyxl





# def indexPage(request):
#     context = {}
#     return render(request, 'index.html', context)

def indexPage(request):
    student_count = Registration.objects.count()
    project_count = Project_info1.objects.count()

    context = {
        'student_count': student_count,
        'project_count': project_count,
        # Add other counts as needed
    }
    return render(request, 'index.html', context)
    
    


def custom_404_view(request, exception):
    return render(request, '404.html', status=404)
    
    
def custom_500_view(request):
    return render(request, '500.html', status=500)


def launch(request):
    context = {}
    return render(request, 'inaugration.html', context)


def curtain(request):
    context = {}
    return render(request, 'curtain.html', context)
    
    
    

def form(request):
    context = {}
    return render(request, 'form.html', context)    


def loginPage(request):
    form = MyForm()
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        form = MyForm(request.POST)
        if form.is_valid():
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('info')
            else:
                messages.info(request, 'Username OR password is incorrect')
        else:
            user = authenticate(request, username=username, password=password)
            if user is None:
                messages.info(request, 'Username OR password is incorrect')
            else:
                messages.info(request, 'incorrect Captcha')

    context = {'form': form}
    return render(request, 'login.html', context)


def logoutUser(request):
    logout(request)
    return redirect('login')


def load_district(request):
    town = request.GET.get('district_id')
    continent = District.objects.filter(state=town).all()
    context = {'continent': continent}
    return render(request, 'district.html', context)


def load_guide(request):
    user = request.user
    register_college = Registration.objects.get(User_ID=request.user)
    college_id = register_college.College_Name
    # print(college_id)
    continent = Registration.objects.filter(College_Name=college_id, Role='Guide').values('id', 'First_name',
                                                                                          'Last_name',
                                                                                          'College_Name__College_Name',
                                                                                          'Name_Of_Department')
    print(continent)
    # college1 = College.objects.filter(id=college_id.id)
    # print(college1)
    # print(college_id.id__College_Name)
    context = {'continent': continent}
    return render(request, 'load_guide.html', context)


#def change_password(request):
#    if request.method == 'POST':
#        form = PasswordChangeForm(request.user, request.POST)
#        if form.is_valid():
#            user = form.save()
#            update_session_auth_hash(request, user)  # Important!
#            messages.success(request, 'Your password was successfully updated!')
#            return redirect('change_password')
#        else:
#            messages.error(request, 'Please correct the error below.')
#    else:
#        form = PasswordChangeForm(request.user)
#    return render(request, 'change_password.html', {
#        'form': form
#    })



def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important!
            messages.success(request, 'Your password was successfully updated!')
            return redirect('change_password')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'change_password.html', {
        'form': form
    })
    

def forgot_password(request):
    return auth_views.PasswordResetView.as_view(template_name='password_reset_form.html')(request)

def password_reset_done(request):
    return auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html')(request)

def password_reset_confirm(request, uidb64=None, token=None):
    return auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html', uidb64=uidb64, token=token)(request)

def password_reset_complete(request):
    return auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html')(request)



def info(request):
    # user = request.user
    # register = Registration.objects.get(User_ID=request.user)
    # role = register.Role
    # group1 = Group.objects.get(name=role)
    # group1.user_set.add(user)

    context = {}

    return render(request, 'info.html', context)


def info2(request):
    # user = request.user
    # register = Registration.objects.get(User_ID=request.user)
    # role = register.Role
    # group1 = Group.objects.get(name=role)
    # group1.user_set.add(user)
    if request.user.is_authenticated:
        return redirect('info')

    context = {}

    return render(request, 'info2.html', context)



def info3(request):

    if request.user.is_authenticated:
        return redirect('info3')

    context = {}

    return render(request, 'info3.html', context)



@login_required(login_url='login')
def profile_update(request):
    try:
        register = Registration.objects.get(User_ID=request.user)
        userinfo = request.user
        form = Update_profile_Form(instance=register)
        if request.method == 'POST':
            form = Update_profile_Form(request.POST, instance=register, )
            if form.is_valid():
                form.save()
    except:
        register = None
        form = Update_profile_Form()

    context = {'register': register, 'form': form, }
    return render(request, 'profileupdate.html', context)


@login_required(login_url='login')
def add_College(request):
    form2 = CollegeForm()
    if request.method == 'POST':

        form2 = CollegeForm(request.POST)

        if form2.is_valid():
            form = form2.save()

            return redirect('login')

    context = {'form2': form2, }
    return render(request, 'College.html', context)




def send_Project_confirmation(to_email, user_name,user_id):
    # Connect to the SMTP server with TLS
    server = smtplib.SMTP('smtp-relay.brevo.com', 587)
    server.starttls()

    # Login to the SMTP server
    server.login('pgstar@ccras.org.in', 'ytORpdj8VrsFDGn6')

    # Compose the email message
    msg = MIMEMultipart()
    msg['Subject'] = 'Project submitted successfully for PG-Star Programme'
    msg['From'] = 'pgstar@ccras.org.in'
    msg['To'] = to_email

    # Create the text part of the message
    text = f'Hello {user_name},\n\nYour Project has been Submitted Successfully.\n\n and your user Id is {user_id}'

    # Attach the text to the message
    msg.attach(MIMEText(text, 'plain'))

    # Send the email
    server.sendmail('pgstar@ccras.org.in', to_email, msg.as_string())

    # Disconnect from the server
    server.quit()

@login_required(login_url='login')
def Project(request):
    user = request.user
    register = Registration.objects.get(User_ID=request.user)
    email = register.Email_ID
    user_name = register.First_name  # Assuming the name field exists in the Registration model
    unique_id = register.User_ID
    form3 = ProjectForm()

    if request.method == 'POST':
        form3 = ProjectForm(request.POST, request.FILES)
        if form3.is_valid():
            try:
                project_instance = form3.save(commit=False)
                project_instance.User_ID = user
                project_instance.Registration_ID = register
                demand_data = form3.cleaned_data

                required_demand = demand_data.get('required_demand', 0)
                institutional_support = demand_data.get('institutional_support', 'no')
                additional_support_value = demand_data.get('additional_support_value', 0)

                if institutional_support == 'yes':
                    total_demand = required_demand - additional_support_value
                else:
                    total_demand = required_demand

                project_instance.total_demand = total_demand
                project_instance.save()
                send_Project_confirmation(email, user_name, unique_id)

                return HttpResponseRedirect(reverse(final_submit, args=(project_instance,)))

            except ValidationError as e:
                error_message = str(e)
                context = {'form3': form3, 'error_message': error_message}
                return render(request, 'Project.html', context)

    context = {'form3': form3}
    return render(request, 'Project.html', context)



@login_required(login_url='login')
def Project1(request):
    user = request.user
    register = get_object_or_404(Registration, User_ID=user)
    email = register.Email_ID
    user_name = register.First_name  # Assuming the name field exists in the Registration model
    unique_id = register.User_ID
    form3 = ProjectForm1()

    allowed_emails = [
        'rinkikataria25@gmail.com',
        'rinkikataria1993@gmail.com',
        'anithakiran2021@gmail.com',
        'anitha9504@gmail.com',
        'anagharanade11@gmail.com',
         'shraddhasatre4@gmail.com',
         'pagare917@gmail.com',
         'harshadadholwade@gmail.com',
        'dr.pallavijadhav1603@gmail.com',
        'abolikurkute1@gmail.com',
        'rushisp565@gmail.com',
        'mohitkhajuria100@gmail.com',
        'thakurdeekshant9295@gmail.com',
        'ahira.athira@gmail.com',
        'mallikajandara.mj@gmail.com',
        'patilsayongeeta76@gmail.com',
        'vrushalihake9@gmail.com',
        'pratikshapalwe192@gmail.com',
        'londhevikrant32@gmail.com',
        'sunitagavhane1996@gmail.com',
        'drabhisheks18@gmail.com',
        'keerthisomashekar2822@gmail.com',
        'vishwapandya170599@gmail.com',
        'shahina151999@gmail.com',
        'drathiraab@gmail.com',
        'savantsneha0110@gmail.com',
        'loveena3655@gmail.com',
        'shivikasharma777@gmail.com',
        'aishwaryakr97@gmail.com',
        'drmuhammedmv@gmail.com',
        'resmimidu@gmail.com',
        'sreesavithri27@gmail.com',
        'Sunidhisj99@gmail.com',
        'seemadesai1999@gmail.com',
        'ashufarash@gmail.com',
        'vdmrunmayeedeshmukh@gmail.com',
        'shubhamgaikwad1899@gmail.com',
        'gopalgangotri77@gmail.com',
        'sanketsangle2@gmail.com',
        'sadanshivashwini83@gmail.com',
        'drvidyapk@gmail.com',
        'drpravalsaxena66@gmail.com',
        'sreekanth.rocks157@gmail.com',
        'roonalibhatkal7@gmail.com',
        'klakshmimanogna@gmail.com',
        'aparnavakiti39@gmail.com',
        'ashishmoda001@gmail.com',
        'ashishmoda001@gmail.com',
        'parikshithar21@gmail.com',
        'ghoralepranalisur@gmail.com',
        'yogitapole1111@gmail.com',
        'anujadhotkar28@gmail.com',
        'pranilraje99@gmail.com',
        'deepikakatariya33@gmail.com',
        'sakshidawale2@gmail.com',
        'anantwanjari03@gmail.com',
        'dr.nikeeta2015@gmail.com',
        'jadhavyogita1561998@gmail.com',
        'tarunsengar56@gmail.com',
        'mehbub734@yahoo.com',
        'rituricha10@gmail.com',
        'amithram2810@gmail.com',
        'tabbu11mulla@gmail.com',
        'dranjaniseth@gmail.com',
        'rohanpol3@gmail.com',
        'prashikgajbhiye25@gmail.com',
        'swatisharma50486@gmail.com',
        'shreya.ayurveda98@gmail.com',
        'drnidhi.aiia2023@gmail.com',
        'shraddhaargulwar30@gmail.com',
        'www.sruthiv645@gmail.com',
        'sumaiya1996akram@gmail.com',
        'monika.verma1208@gmail.com',
        'shettyvishruthavishwanath@gmail.com',
        'shubhangijaya@gmail.com',
        'akashdubey2105@gmail.com',
        'gaurikolhe02@gmail.com',
        'gangawanes710@gmail.com',
        'ramyashreehs30@gmail.com',
        'snspoorthi@gmail.com',
        'benurlaxmi059@gmail.com',
        'gramasrisahana@gmail.com',
        'chethangowdru1912@gmail.com',
        'rohittatpalliwar3007@gmail.com',
        'anushachauhan25@gmail.com',
        'samruddhinarawade@gmail.com',
        'amirthalakshmi02@gmail.com',
        'sreeranjani2402@gmail.com',
        'ulkasangalage@gmail.com',
        'pratikshasadmane31@gmail.com',
        'ruchajoshi.jpp@gmail.com',
        'pratikshasuryawanshi1587@gmail.com',
        'netkeshweta37@gmail.com',
        'khairnarprajakta10@gmail.com',
        'aeonveda20@gmail.com',
        'govindrag1994@gmail.com',
        'dr.dhanyajiju.ddj@gmail.com',
        'anishappm98@gmail.com',
        'gagist1999@gmail.com',
        'sg15121998@gmail.com',
        'drathirapanangavil@bhu.ac.in',
        'mahadevrajuims@gmail.com',
        'drashokraj94@gmail.com',
        'kanika.nainwal@bhu.ac.in',
        'vaibhavishiremath116@gmail.com',
        'aromasdas@gmail.com',
        'vvijayfd123456@gmail.com',
        'tashubannikoppa@gmail.com',
        'guptapratik138@gmail.com',
        'charchipriyanka1@gmail.com',
        'guptachandrakant227@gmail.com',
        'gomzhir@gmail.com',
        'sakshihadap98@gmail.com',
        'draryamohandas@gmail.com',
        'drbinikiran@gmail.com',
        'drminal168@gmail.com',
        'drnandakishorvenugopal@gmail.com',
        'drsuragsu333@gmail.com',
        'anjanasajikmr@gmail.com',
        'ksruthi676@gmail.com',
        'sayalipahurkar52@gmail.com',
        'akashdubey2105@gmail.com',
        'Samikshaa21a@gmail.com',  
        'sailash1999@gmail.com',  
        'drapoorva4499@gmail.com',  
        'archkirar@gmail.com',  
        'meenalsingal1@gmail.com',  
        'dr.rj0001@gmail.com',  
        'anjugandash@gmail.com',  
        'nk7876477@gmail.com',  
        'abhishekthakur164158@gmail.com',  
        'my929060@gmail.com',  
        'vipashasirsa@gmail.com',  
        'Akashdubey2105@gmail.com',
        'patidarnilesh75@gmail.com',  
        'patidarnilesh75@gmail.com',  
        'smrutisikhabehera34@gmail.com',  
        'pavangawali2204@gmail.com',  
        'shivanikamble0129@gmail.com',  
        'bhaktikhatri22@gmail.com',  
        'mukteshwar557@gmail.com',  
        'drrejeeshskr@gmail.com',
        'shivompathak1999@gmail.com',  
        'ravina23itsme@gmail.com',  
        'ramtekesonal72@gmail.com',  
        'nandnichoudhari97@gmail.com',  
        'ayu456chandil@gmail.com',  
        'saxenaharshita51297@gmail.com',  
        'sushmitasoni67016@gmail.com',  
        'jyotirajput6077@gmail.com',  
        'ravindranulikkal@gmail.com',  
        'moulirules@gmail.com',  
        'vaidyalikhith01@gmail.com',  
        'subhrajyotimoharana2000@gmail.com',  
        'manjuwali99@gmail.com',  
        'koushikgumdal500@gmail.com',  
        'aniketughade011@gmail.com',  
        'aayusoni257@gmail.com',
        'kirtangohil195@gmail.com',  
        'kinjalkalola1999@gmail.com',  
        'mallikabhat335@gmail.com',  
        'keerthibsubbaiah647@gmail.com',  
        'rajavenkatasai6@gmail.com',  
        'eakshayrao44@gmail.com',  
        'himanshi7741@gmail.com',  
        'akhilakandimalla5@gmail.com',
        'reachyourlimit24@gmail.com',
        'shahistaheenabhannu@gmail.com',
        'drpritesh@sdmayurbangalore.in',
        'dr.thanmayeerao@gmail.com',
        'arigasameeksha3@gmail.com',
        'drarvind029@gmail.com',
        'bharadhwajayu1999@gmail.com',
        'dayaa8313@gmail.com',
        'ippawarrani7@gmail.com',
        'swamidrjyoti@gmail.com',
        'nehaupa12@gmail.com',
        'puneethjayesh@gmail.com',
        'jyotsna33@gmail.com',
        'mishravikas21111997@gmail.com',
        'NEHAKHANDELWAL096@gmail.com',
        'chinmayimk98@gmail.com',
        'sakshichahar96@gmail.com',
        'draishwaryajoshi1308@gmail.com',
        'patilspoorti900@gmail.com',
        'rawatarchu874@gmail.com',  
        'sharma.eshta@gmail.com',  
        'diksha251sharma@gmail.com',  
        'palvi009618@gmail.com',  
        'arkaajimal@gmail.com',  
        'drprarthanapatel327@gmail.com',  
        'riyapatel2634@gmail.com',  
        'vekariapooja206@gmail.com',  
        'aditigolam894@gmail.com',  
        'manasvyas6@gmail.com',  
        'parmarkrupa41@gmail.com',  
        'joyalpatel8432@gmail.com',  
        'tusharnautiyal11@gmail.com',  
        'usmandhange@gmail.com',  
        'jadhavpranali1412@gmail.com',  
        'chetalik3@gmail.com',  
        'tanmayeebhoir24@gmail.com' 
        'Sumachandrappa1112@gmail.com',  
        'shrutikreddy08@gmail.com',  
        'shrutimali789@gmail.com',  
        'manogna.s.m@gmail.com',  
        'sengaryashwant98@gmail.com',  
        'vmakkalli@gmail.com',  
        'bhatananya17@gmail.com',  
        'suchindra1610@gmail.com',  
        'emkashi6755@gmail.com',  
        'shreyar7760@gmail.com',  
        'namrathamv47@gmail.com',  
        'pctpoornachandrathejaswini@gmail.com',  
        'vinuvinod1999@gmail.com',  
        'sharathmethre@gmail.com',  
        'sonalmehkar@gmail.com',  
        'anandana1001@gmail.com',  
        'vibhavdwivedi001@gmail.com',
        'Sumachandrappa1112@gmail.com'
        'karthika28arumugam@gmail.com',
        'suchitawr24@gmail.com',
        'pawarupasana158@gmail.com',
        '2302432050001@paruluniversity.ac.in',
        '2302432020001@paruluniversity.ac.in',
        'dr.kmanjunath06@gmail.com',
        '2302432150002@paruluniversity.ac.in',
        '2302432040001@paruluniversity.ac.in',
        'prernasaini0001@gmail.com',
        'shivangitiwari02april@gmail.com',
        'vrushshinde727@gmail.com',
        'komalgund2500@gmail.com',
        'poojaramlakhane@gmail.com',
        'ankitbansode703@gmail.com',
        'drish1692@gmail.com',
        'anaghababu012@gmail.com',
        'akankshameshram25@gmail.com',
        'kadambilshilpa@gmail.com',
        'tanmayeebhoir24@gmail.com',
        'vandhu.ns@gmail.com',
        'preethihegdepai@gmail.com',
        'sushmithakgg@gmail.com',
        'kavanasatishhegde312@gmail.com',
        'afnanaps007@gmail.com',
        'mahesh.ganachari25@gmail.com',
        'kshreeraksha@gmail.com',
        'nehasajagane120@gmail.com',
        'manalisb29@gmail.com',
        'nehamore01999@gmail.com',
        'mamziya09@gmail.com',
        'drshitalpatil132@gmail.com',
        'rathor026@gmail.com',
        '2302022130010@paruluniversity.ac.in',
        'pavihunnur@gmail.com',
        'appums1999@gmail.com',
        'nithinvsnv@gmail.com',
        'pratimapatil4231@gmail.com',
        'tanujabmtanu2815@gmail.com',
        'pkyadahalli99@gmail.com',
        'divyajain12527@gmail.com',
        'shaharesmruti@gmail.com',
        'prachijadhav1203@gmail.com',
        'pallucph@gmail.com',
        'satonesamiksha@gmail.com',
        'chaurasiyavik123@gmail.com',
        'sunnyprakashkhule@gmail.com',
        'anjalilangyain08@gmail.com',
        'prachibrahma1999@gmail.com',
        'divyajain12527@gmail.com',
        'shaharesmruti@gmail.com',
        'poorvasharma110499@gmail.com',
        'mistryvimal6783@gmail.com',
        'vismitapatel931@gmail.com',
        'riddhi.amreliya98@gmail.com',
        'sakshichalotra1996@gmail.com',
        'naitikgopiani1998@gmail.com',
		'sachindkar@gmail.com',
        'rutuighare22@gmail.com',
        'akashvanaja07@gmail.com',
        'aartikharode7@gmail.com',
        'omkargiri499@gmail.com',
        'nehahpatil1999@gmail.com',
        'vaishuadeshmukh@gmail.com',
        'kinimanasi09@gmail.com',
        'aishwarya7ssheth@gmail.com',
        'wbddg123@gmail.com',
        'soumyabb1999@gmail.com',
        'jsambit.das5@gmail.com',
        'khandekarshama@gmail.com',
        'amit96sahu@gmail.com',
        'rupaliyadavbsp1995@gmail.com',
        'anjusonkar21@gmail.com',
        'masumsharma95@gmail.com',
        'aryan2jaiswal@gmail.com',
        'arpithak166@gmail.com',
        'dhyanranjan96@gmail.com',
        'anaghakomalan98@gmail.com',
        'dhaaniyaanubhuti7@gmail.com',
        'meghab1998@gmail.com',
        'dr.soniyaseshan@gmail.com',
        'shivmahajan78d@gmail.com',
        'cheshtagautam52@gmail.com',
        'iamkomalsharm@gmail.com',
        'dryogita.ptsr@gmail.com',
        'drsupriyapriyadarshini@gmail.com',
        'priyankasalvi191380@gmail.com',
        'ccrasphd@gmail.com',
        'Priyankasalvi191380@gmail.com',
        'drritaamabavata@yahoo.in',





        

 ]
 
 

    if request.method == 'POST':
        form3 = ProjectForm1(request.POST, request.FILES)
        if form3.is_valid():
            if email in allowed_emails:
                # Check if a project has already been submitted with this email
                if Project_info1.objects.filter(Registration_ID=register).exists():
                    error_message = "A project has already been submitted with this email."
                    context = {'form3': form3, 'error_message': error_message}
                    return render(request, 'Project1.html', context)
                
                try:
                    project_instance = form3.save(commit=False)
                    project_instance.User_ID = user
                    project_instance.Registration_ID = register
                    demand_data = form3.cleaned_data

                    required_demand = demand_data.get('required_demand', 0)
                    institutional_support = demand_data.get('institutional_support', 'no')
                    additional_support_value = demand_data.get('additional_support_value', 0)

                    if institutional_support == 'yes':
                        total_demand = required_demand - additional_support_value
                    else:
                        total_demand = required_demand

                    project_instance.total_demand = total_demand
                    project_instance.save()
                    # send_Project_confirmation(email, user_name, unique_id)

                    return HttpResponseRedirect(reverse('final_submit1', args=(project_instance.id,)))

                except ValidationError as e:
                    error_message = str(e)
                    context = {'form3': form3, 'error_message': error_message}
                    return render(request, 'Project1.html', context)
            else:
                error_message = "You are not authorized to submit this project."
                context = {'form3': form3, 'error_message': error_message}
                return render(request, 'Project1.html', context)

    context = {'form3': form3}
    return render(request, 'Project1.html', context)

@login_required(login_url='login')
## Reviewer
def Reviewer(request):
    form2 = ReviewerForm()
    if request.method == 'POST':

        form2 = ReviewerForm(request.POST)

        if form2.is_valid():
            form = form2.save()

            return redirect('info')

    context = {'form2': form2, }
    return render(request, 'Reviewer.html', context)


# def registerPage(request):
#     form1 = CreateUserForm()
#     form2 = RegistrationForm()

#     if request.method == 'POST':
#         form1 = CreateUserForm(request.POST)
#         form2 = RegistrationForm(request.POST)

#         if form1.is_valid() and form2.is_valid():
#             form = form1.save(commit=False)
#             # form.is_active = False
#             form.save()
#             username = form1.cleaned_data.get('username')

#             auth1 = form2.save(commit=False)
#             auth1.User_ID = form
#             auth1.Email_ID = form.email
#             auth1.save()
#             email_user = form.email

#             register = Registration.objects.get(User_ID=form)
#             role = register.Role
#             group1 = Group.objects.get(name=role)
#             group1.user_set.add(form)
#             current_site = get_current_site(request)
#             # print(form.objects, 'oo')
#             subject = 'Activate Your MySite Account'
#             # message = render_to_string('account_activation_email.html', {
#             #     'user': form,
#             #     'domain': current_site.domain,
#             #     'uid': urlsafe_base64_encode(force_bytes(form.pk)),
#             #     'token': account_activation_token.make_token(form),
#             #     })
#             # form.email_user(subject, message)

#             #message = render_to_string('account_activation_email.html', {
#             #    'user': form,
#             #    'domain': current_site.domain,
#             #    'uid': urlsafe_base64_encode(force_bytes(form.pk)),
#            #     'token': account_activation_token.make_token(form),
#             #})
#             # user.email_user(subject, message)

#             # send_mail(subject, message, 'spark-ccras@mail.com', [email_user], )
#             return redirect('login')

#             messages.success(request, 'Account was created for ' + username)
#         else:
#             context = {'form1': form1, 'form2': form2}
#             return render(request, 'register.html', context)

#     context = {'form1': form1, 'form2': form2}
#     return render(request, 'register.html', context)

def registerPage(request):
    form1 = CreateUserForm()
    form2 = RegistrationForm()

    if request.method == 'POST':
        form1 = CreateUserForm(request.POST)
        form2 = RegistrationForm(request.POST)

        if form1.is_valid() and form2.is_valid():
            email = form1.cleaned_data.get('email')
            if User.objects.filter(email=email).exists():
                # If email already exists, display an error message
                print("Email exists")
                messages.error(request, 'Email already exists')
                context = {'form1': form1, 'form2': form2}
                return render(request, 'register.html', context)
       

            form = form1.save(commit=False)
            form.save()
            username = form1.cleaned_data.get('username')

            auth1 = form2.save(commit=False)
            auth1.User_ID = form
            auth1.Email_ID = form.email
            auth1.save()
            email_user = form.email

            register = Registration.objects.get(User_ID=form)
            role = register.Role
            group1 = Group.objects.get(name=role)
            group1.user_set.add(form)
            current_site = get_current_site(request)

            subject = 'Activate Your MySite Account'
            send_registration_confirmation(form.email)

            messages.success(request, 'Account has been created for ' + username + '. Registration confirmation email sent to the registered email id.')
            return redirect('login')
            messages.success(request, 'Account has been created for ' + username)
        else:
            context = {'form1': form1, 'form2': form2}
            return render(request, 'register.html', context)

    context = {'form1': form1, 'form2': form2}
    return render(request, 'register.html', context)


def send_registration_confirmation(to_email):


    # Connect to the SMTP server with TLS
    server = smtplib.SMTP('email-smtp.ap-south-1.amazonaws.com', 587)
    server.starttls()

    # Login and send email
    server.login('AKIA5HY7YXTUSOCDZCHV', 'BCLH7MtWZT+NXaK2OYTFvqBndg0Ie10H11RMmuKownhF')
    
    msg = MIMEText('Greetings, Thank you for the successful registration in CCRAS PG-STAR (Scheme for Training in Ayurveda Research for Post-Graduate Scholars) Session 04 for the PG .')
    msg['Subject'] = 'Registration successful for PG STAR session 04'
    msg['From'] = 'pgstar@ccras.org.in'
    msg['To'] = to_email

    server.sendmail('pgstar@ccras.org.in', to_email, msg.as_string())

    # Disconnect from the server
    server.quit()

def account_activation_sent(request):
    return render(request, 'account_activation_sent.html')


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and account_activation_token.check_token(user, token):
        user_obj = Registration.objects.get(User_ID=user.id)
        user.is_active = True
        user.registration.email_confirmed = True
        user.save()
        login(request, user)
        return redirect('login')
    else:
        return render(request, 'account_activation_invalid.html')


### Guide View

@login_required(login_url='login')
def view_Guide(request):
    form4 = Guide_Info.objects.all()

    context = {'form4': form4}
    return render(request, 'view_Guide.html', context)


@login_required(login_url='login')
def Guide_View(request, pk):
    form3 = Project_info1.objects.get(id=pk)

    context = {'form3': form3}
    return render(request, 'Guide_View.html', context)


#  Project view
@login_required(login_url='login')
def view_Project(request, pk):
    form3 = Project_info1.objects.get(id=pk)

    context = {'form3': form3}
    return render(request, 'view_Project.html', context)


# - Total Survey--->
@login_required(login_url='login')
def total_survey(request):
    project = Project_info.objects.all()
    context = {'project': project}
    return render(request, 'total_survey.html', context)


# @login_required(login_url='login')


##Vieww survey
@login_required(login_url='login')
def view_survey(request):
    context = {}
    return render(request, 'view_survey.html', context)


## Update Survey
def send_Projectt_confirmation(to_email,user_name,unique_id):
    # Connect to the SMTP server with TLS
    server = smtplib.SMTP('email-smtp.ap-south-1.amazonaws.com', 587)
    server.starttls()

    # Login and send email
    server.login('AKIA5HY7YXTUSOCDZCHV', 'BCLH7MtWZT+NXaK2OYTFvqBndg0Ie10H11RMmuKownhF')

    msg = MIMEText(f'Dear {user_name},Thank you for applying in the CCRAS PG-STAR (Scheme for Training in Ayurveda Research for Post-Graduate Scholars) Session 02 for the PG admission batch 2022-23. Your PG STAR ID is {unique_id}.please use this ID in all your future communications. ''. ')
    msg['Subject'] = 'Thank your project is submitted successfully'
    msg['From'] = 'pgstar@ccras.org.in'
    msg['To'] = to_email

    server.sendmail('pgstar@ccras.org.in', to_email, msg.as_string())

    # Disconnect from the server
    server.quit()
## Update Survey

@login_required(login_url='login')
def final_submit(request, pk):
    user = request.user
    register = Registration.objects.get(User_ID=user)
    socio = Project_info1.objects.get(id=pk)
    email = register.Email_ID
    user_name = register.First_name
    unique_id = socio.unique_id

    form3 = ProjectForm(instance=socio)
    if request.method == 'POST':
        form3 = ProjectForm(request.POST, request.FILES, instance=socio)
        if form3.is_valid():
            auth1 = form3.save(commit=False)
            auth1.User_ID = user
            auth1.Registration_ID = register
            auth1.final_submit = 'Yes'
            auth1.save()
            send_Projectt_confirmation(email,user_name,unique_id)
            return redirect('Bank')
        else:
            context = {'form3': form3, 'socio': socio, }
            return render(request, 'update_survey.html', context)

    context = {'form3': form3, 'socio': socio, }
    return render(request, 'update_survey.html', context)
    

@login_required(login_url='login')
def final_submit1(request, pk):
    user = request.user
    register = Registration.objects.get(User_ID=user)
    socio = Project_info1.objects.get(id=pk)
    email = register.Email_ID
    user_name = register.First_name
    unique_id = socio.unique_id

    form3 = ProjectForm1(instance=socio)
    if request.method == 'POST':
        form3 = ProjectForm1(request.POST, request.FILES, instance=socio)
        if form3.is_valid():
            auth1 = form3.save(commit=False)
            auth1.User_ID = user
            auth1.Registration_ID = register
            auth1.final_submit = 'Yes'
            auth1.save()
            #send_Projectt_confirmation(email,user_name,unique_id)
            return redirect('Bank')
        else:
            context = {'form3': form3, 'socio': socio, }
            return render(request, 'update_survey1.html', context)

    context = {'form3': form3, 'socio': socio, }
    return render(request, 'update_survey1.html', context)
    

##Delete Survey

@login_required(login_url='login')
def delete(request, pk):
    socio = Project_info.objects.get(id=pk)

    if request.method == "POST":
        socio.delete()
        return redirect('total_survey')

    context = {'socio': socio}
    return render(request, 'delete.html', context)


#  Download concent form


def load_district(request):
    town = request.GET.get('district_id')
    continent = District.objects.filter(state=town).all()
    continent1 = District.objects.filter(state=town).all().count()
    print(continent1)
    context = {'continent': continent}
    return render(request, 'district.html', context)


# correction needed from here

# Reviewer View



# View for view remarks

@login_required(login_url='login')
def Remarks(request):
    form4 = Project_info1.objects.filter(final_submit='Yes')
    project_remark_data = []

    for project in form4:
        reviews = Review_Project_Score1.objects.filter(project=project)

        reviewer1 = project.Reviewer_ID1
        reviewer2 = project.Reviewer_ID2
        reviewer3 = project.Reviewer_ID3

        reviewer1_data = {
            'reviewer_name': f"{reviewer1.First_name} {reviewer1.Last_name}" if reviewer1 else 'N/A',
            'remarks': 'N/A',
            'date': 'N/A',
            'marks': 0.0
        }
        reviewer2_data = {
            'reviewer_name': f"{reviewer2.First_name} {reviewer2.Last_name}" if reviewer2 else 'N/A',
            'remarks': 'N/A',
            'date': 'N/A',
            'marks': 0.0
        }
        reviewer3_data = {
            'reviewer_name': f"{reviewer3.First_name} {reviewer3.Last_name}" if reviewer3 else 'N/A',
            'remarks': 'N/A',
            'date': 'N/A',
            'marks': 0.0
        }

        total_marks = 0.0

        for review in reviews:
            if reviewer1 and review.Reviewer == reviewer1:
                reviewer1_data['remarks'] = review.Remarks or 'N/A'
                reviewer1_data['date'] = review.Review_Date or 'N/A'
                reviewer1_data['marks'] = review.Total_Marks_review or 0.0
                total_marks += review.Total_Marks_review or 0.0

            elif reviewer2 and review.Reviewer == reviewer2:
                reviewer2_data['remarks'] = review.Remarks or 'N/A'
                reviewer2_data['date'] = review.Review_Date or 'N/A'
                reviewer2_data['marks'] = review.Total_Marks_review or 0.0
                total_marks += review.Total_Marks_review or 0.0

            elif reviewer3 and review.Reviewer == reviewer3:
                reviewer3_data['remarks'] = review.Remarks or 'N/A'
                reviewer3_data['date'] = review.Review_Date or 'N/A'
                reviewer3_data['marks'] = review.Total_Marks_review or 0.0
                total_marks += review.Total_Marks_review or 0.0

        # Calculate reviewer 1 and 2 marks difference
        marks_difference_1_2 = abs(reviewer1_data['marks'] - reviewer2_data['marks'])

        # Update total marks in project
        project.Total_Marks = total_marks
        project.save()

        project_remark_data.append({
            'project': project,
            'reviewer1': reviewer1_data,
            'reviewer2': reviewer2_data,
            'reviewer3': reviewer3_data,
            'reviewer_id1': f"{reviewer1.First_name} {reviewer1.Last_name}" if reviewer1 else 'N/A',
            'reviewer_id2': f"{reviewer2.First_name} {reviewer2.Last_name}" if reviewer2 else 'N/A',
            'reviewer_id3': f"{reviewer3.First_name} {reviewer3.Last_name}" if reviewer3 else 'N/A',
            'marks_difference_1_2': marks_difference_1_2
        })

    return render(request, 'Remarks.html', {'project_remark_data': project_remark_data})




@login_required(login_url='login')
def ViewRemarks(request, pk):
    form3 = Project_info1.objects.get(id=pk)
    form4 = Review_Project_Score1.objects.filter(project=form3)
    context = {'form3': form3, 'form4': form4}
    return render(request, 'ViewRemarks.html', context)

@login_required(login_url='login')
def View_Of_Reviewer(request, pk):
    form3 = Project_info1.objects.get(id=pk)
    form4 = Review_Project_Score1.objects.filter(project=form3)
    context = {'form3': form3, 'form4': form4}
    return render(request, 'View_Of_Reviewer.html', context)


# update remarks
@login_required(login_url='login')
def updateRemarks(request, pk):
    user = request.user
    register = get_object_or_404(Registration, User_ID=user)
    project1 = get_object_or_404(Project_info1, id=pk)
    
    try:
        remarks = Review_Project_Score1.objects.get(project=project1, Reviewer=register)
        if remarks is not None:
            return HttpResponse("<h2>Already reviewed</h2>")
    except Review_Project_Score1.DoesNotExist:
        remarks = None
    
    if request.method == 'POST':
        form = Review_MarksForm1(request.POST)
        if form.is_valid():
            review_instance = form.save(commit=False)
            review_instance.user = user
            review_instance.Reviewer = register
            review_instance.project = project1
            
            # Ensure Remarks and Review_Date are correctly assigned
            review_instance.Remarks = form.cleaned_data['Remarks']
            review_instance.Review_Date = form.cleaned_data['Review_Date']
            
            # Calculate total marks as sum of all fields
            total_marks = (
                (review_instance.Objectives or 0.0) +
                (review_instance.Procedures_Method_of_data_collection or 0.0) +
                (review_instance.Appropriateness_of_Study_Design or 0.0) +
                (review_instance.Assessment_tools or 0.0) +
                (review_instance.Appropriateness_of_methods_of_data_analysis or 0.0) +
                (review_instance.Novelty_of_ideas or 0.0) +
                (review_instance.New_approach_in_existing_concepts or 0.0) +
                (review_instance.Formulation_of_problem_and_hypotheses or 0.0) +
                (review_instance.Significance_of_research_question or 0.0) +
                (review_instance.Relevance_in_terms_of_Translational_value or 0.0) +
                (review_instance.Appropriateness_of_timeline or 0.0) +
                (review_instance.Achievability_of_Objectives or 0.0)
            )
            
            review_instance.Total_Marks_review = total_marks
            review_instance.save()
            
            return redirect('ReviewerRemarks')  # Redirect to success page
            
    else:
        # Initial form instantiation including existing Total_Marks_review value
        try:
            remarks = Review_Project_Score1.objects.get(project=project1, Reviewer=register)
            initial_data = {
                'Total_Marks_review': remarks.Total_Marks_review
            }
            form = Review_MarksForm1(instance=remarks, initial=initial_data)
        except Review_Project_Score1.DoesNotExist:
            form = Review_MarksForm1()
    
    context = {'form': form, 'project1': project1}
    return render(request, 'updateRemarks.html', context)


def send_Assign_Project_confirmation(to_email, user_name, unique_id, project_title):
    # Connect to the SMTP server with TLS
    server = smtplib.SMTP('email-smtp.ap-south-1.amazonaws.com', 587)
    server.starttls()

    # Replace with your SMTP credentials
    smtp_username = 'AKIA5HY7YXTUSOCDZCHV'
    smtp_password = 'BCLH7MtWZT+NXaK2OYTFvqBndg0Ie10H11RMmuKownhF'

    # Login to SMTP server
    server.login(smtp_username, smtp_password)

    # Compose email message
    msg = MIMEText(f'Dear {user_name},\n\nYou have been assigned with the research proposal entitled "{project_title}" submitted by “PG-STAR ID {unique_id}” for review. It is kindly requested to evaluate the same within 14 days of receipt of the proposal. Please ensure that you submit your review at the earliest. Your prompt response in this regard will facilitate timely execution of the technical review.\n\nRegards,\nCCRAS PG-STAR Team')
    msg['Subject'] = 'Research Proposal Assignment'
    msg['From'] = 'pgstar@ccras.org.in'
    msg['To'] = to_email

    # Send email
    server.sendmail('pgstar@ccras.org.in', to_email, msg.as_string())

    # Disconnect from the server
    server.quit()

@login_required(login_url='login')
def AssignReviewer(request, pk):
    project1 = Project_info1.objects.get(id=pk)
    form5 = AssignReviewerForm(instance=project1)
    
    if request.method == 'POST':
        form5 = AssignReviewerForm(request.POST, request.FILES, instance=project1)
        if form5.is_valid():
            form5.save()

            project1.refresh_from_db()

            # Extract email and name of reviewers
            reviewer1_email = project1.Email_ID1
            reviewer1_name = project1.Reviewer_ID1.First_name if project1.Reviewer_ID1 else None
            reviewer2_email = project1.Email_ID2 if project1.Reviewer_ID2 else None
            reviewer2_name = project1.Reviewer_ID2.First_name if project1.Reviewer_ID2 else None
            reviewer3_email = project1.Email_ID3 if project1.Reviewer_ID3 else None
            reviewer3_name = project1.Reviewer_ID3.First_name if project1.Reviewer_ID3 else None

            unique_id = project1.unique_id
            project_title = project1.Project_Title

            # Debugging: Check if emails are correct
            print(f"Reviewer 1: {reviewer1_email}, Name: {reviewer1_name}")
            print(f"Reviewer 2: {reviewer2_email}, Name: {reviewer2_name}")
            print(f"Reviewer 3: {reviewer3_email}, Name: {reviewer3_name}")

            # Send email confirmation only if reviewer exists
            if reviewer1_email and reviewer1_name:
                send_Assign_Project_confirmation(reviewer1_email, reviewer1_name, unique_id, project_title)
            if reviewer2_email and reviewer2_name:
                send_Assign_Project_confirmation(reviewer2_email, reviewer2_name, unique_id, project_title)
            if reviewer3_email and reviewer3_name:
                send_Assign_Project_confirmation(reviewer3_email, reviewer3_name, unique_id, project_title)

            return redirect('/Remarks')

    context = {'form5': form5}
    return render(request, 'AssignReviewer.html', context)






# Views to  add marks

@login_required(login_url='login')
def Marks(request):
    form6 = Project_info1.objects.all()

    context = {'form6': form6}
    return render(request, 'updateRemarks.html', context)


def dictfetchall(cursor):
    # "Return all rows from a cursor as a dict"
    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns, row))
        for row in cursor.fetchall()
    ]


@login_required(login_url='login')
def ReviewerRemarks(request):
    user = request.user
    try:
        # Fetch the Registration object for the logged-in user
        register = Registration.objects.get(User_ID=user)
        
        # Filter Project_info1 objects where the reviewer is assigned
        form4 = Project_info1.objects.filter(
            Q(Reviewer_ID1=register) | Q(Reviewer_ID2=register) | Q(Reviewer_ID3=register))
        
        # Prefetch related projects and their reviews
        form6 = form4.prefetch_related('project_ID1').all()
        
        form7 = Review_Project_Score1.objects.filter(Reviewer=register)
        
    except Registration.DoesNotExist:
        # Handle case where Registration does not exist for the user
        register = None
        form4 = None
        form6 = None
        form7 = None

    context = {
        'form4': form4,
        'form6': form6,
        'form7': form7,
    }
    return render(request, 'ReviewerRemarks.html', context)

@login_required(login_url='login')
# Student Project
def StudentProject(request):
    try:
        user = request.user
        form3 = Project_info1.objects.filter(User_ID=user)
    except:
        user = None
        form3 = None
    context = {'form3': form3}
    return render(request, 'StudentProject.html', context)


# Guide Project
@login_required(login_url='login')
def StudentGuide(request):
    user = request.user
    try:
        guide = Registration.objects.get(User_ID=user)
        form3 = Project_info1.objects.filter(Guide_ID=guide)
    except:
        guide = None
        form3 = None
    context = {'form3': form3}
    return render(request, 'StudentGuide.html', context)


### Defining Roles for Student and Guide
@login_required(login_url='login')
def Guide(request):
    form4 = GuideForm()

    if request.method == 'POST':

        form4 = GuideForm(request.POST)

        if form4.is_valid():
            form = form4.save()

            return redirect('info')

    context = {'form4': form4, }
    return render(request, 'Guide.html', context)


@login_required(login_url='login')
def add_reviewer(request):
    form1 = CreateUserForm()
    form2 = RegistrationForm()
    if request.method == 'POST':
        form1 = CreateUserForm(request.POST)
        form2 = RegistrationForm(request.POST)
        if form1.is_valid() and form2.is_valid():
            form = form1.save(commit=False)
            # form.is_active = False
            form.save()
            username = form1.cleaned_data.get('username')
            auth1 = form2.save(commit=False)
            auth1.User_ID = form
            auth1.Email_ID = form.email
            auth1.save()
            email_user = form.email

            register = Registration.objects.get(User_ID=form)
            role = register.Role
            group1 = Group.objects.get(name='Reviewer')
            group1.user_set.add(form)

            return redirect('reviewer_list')
            # messages.success(request, 'Account was created for ' + username)
        else:
            context = {'form1': form1, 'form2': form2}
            return render(request, 'add_reviewer.html', context)

    context = {'form1': form1, 'form2': form2}
    return render(request, 'add_reviewer.html', context)


def send_reregistration_confirmation(to_email, login_id):
    server = smtplib.SMTP('email-smtp.ap-south-1.amazonaws.com', 587)
    server.starttls()

    server.login('AKIA5HY7YXTUSOCDZCHV', 'BCLH7MtWZT+NXaK2OYTFvqBndg0Ie10H11RMmuKownhF')
    
    email_template = f"""
    Dear {login_id},
    
    Greetings for the day!
    
    We express our heartfelt gratitude for providing us your willingness to review proposals under PG-STAR Session 02. Your account has been successfully created.
    
    Please keep your credentials secure:
    
    Link of Portal: https://pgstar.ccras.org.in/
    Login ID: {login_id}
    Password: Pgstar@2223
    
    You will receive notification upon the assignment of projects. It is hereby kindly requested to evaluate the same within 14 days of receipt of the proposal.Your prompt response in this regard will facilitate for timely execution of the technical review. It is hereby requested to use this link (https://pgstar.ccras.org.in/reset_password/) for the purpose of resetting password if necessary.
    
    Regards,
    CCRAS PG-STAR Team
    """
    
    msg = MIMEText(email_template)
    msg['Subject'] = 'Registration successful for PG STAR session 02'
    msg['From'] = 'pgstar@ccras.org.in'
    msg['To'] = to_email

    server.sendmail('pgstar@ccras.org.in', to_email, msg.as_string())

    server.quit()



@login_required(login_url='login')
def reviewer_list(request):
    register = Registration.objects.filter(is_reviewer=True)
    context = {'register': register, }
    return render(request, 'reviewer_list.html', context)


class CollegeListView(ListView):
    model = College
    template_name = 'college_list.html'
    context_object_name = 'books'
    paginate_by = 50

    def get_context_data(self, **kwargs):
        context = super(CollegeListView, self).get_context_data(**kwargs)
        books = self.get_queryset()
        page = self.request.GET.get('page')
        paginator = Paginator(books, self.paginate_by)
        try:
            books = paginator.page(page)
        except PageNotAnInteger:
            books = paginator.page(1)
        except EmptyPage:
            books = paginator.page(paginator.num_pages)
        context['books'] = books
        return context


class CollegeDetailView(DetailView):
    model = College
    template_name = 'college_detail.html'
    context_object_name = 'book'


class CollegeUpdateView(UpdateView):
    model = College
    template_name = 'college_update.html'
    context_object_name = 'book'
    fields = ('College_Name', 'College_Address', 'State',)

    def get_success_url(self):
        return reverse('college-detail', kwargs={'pk': self.object.id})


class CollegeCreateView(CreateView):
    model = College
    template_name = 'college_create.html'
    fields = ('College_Name', 'College_Address', 'State',)
    success_url = reverse_lazy('college-list')


class CollegeDeleteView(DeleteView):
    model = College
    template_name = 'college_delete.html'
    success_url = reverse_lazy('college-list')


def handler404(request, *args, **argv):
    response = render('404.html', {},
                      context_instance=RequestContext(request))
    response.status_code = 404
    return response


def handler500(request, *args, **argv):
    response = render('500.html', {},
                      context_instance=RequestContext(request))
    response.status_code = 500
    return response


@receiver(user_logged_in)
def remove_other_sessions(sender, user, request, **kwargs):
    # remove other sessions
    Session.objects.filter(usersession__user=user).delete()

    request.session.save()

    UserSession.objects.get_or_create(
        user=user,
        session_id=request.session.session_key
    )
    return redirect('login')


def Bank(request):
    form8 = Bank_DetailsForm()
    User = request.user

    if request.method == 'POST':

        form8 = Bank_DetailsForm(request.POST)

        if form8.is_valid():
            auth1 = form8.save(commit=False)

            auth1.User = User

            auth1.save()
            messages.success(request, 'Bank Details are Submitted ')

            return redirect('StudentProject')

    context = {'form8': form8, }
    return render(request, 'Bank.html', context)




# Student Project
@login_required(login_url='login')
def TotalReport(request):
    try:
        user = request.user
        #form9 = Report_DetailsForm.objects.filter(User_ID=user)
        form9 = Report_DetailsForm.objects.all()
    except:
        user = None
        form9 = None
    context = {'form9': form9}
    return render(request, 'TotalReport.html', context)


def Report(request):
    form9 = Report_DetailsForm()
    user = request.user

    if request.method == 'POST':

        form9 = Report_DetailsForm(request.POST)

        if form9.is_valid():
            auth1 = form9.save(commit=False)
            auth1.User_ID = user
            auth1.save()

            messages.success(request, 'Report was Submitted ')

            return redirect('TotalReport')

    context = {'form9': form9, }
    return render(request, 'Report.html', context)


@login_required(login_url='login')
# Student Project
def StudentProject1(request):
    try:
        user = request.user
        form3 = Project_info1.objects.filter(User_ID=user)
    except:
        user = None
        form3 = None
    context = {'form3': form3}
    return render(request, 'StudentProject1.html', context)


@login_required(login_url='login')
def view_Project1(request, pk):
    form3 = Project_info1.objects.get(id=pk)

    context = {'form3': form3}
    return render(request, 'view_Project1.html', context)
    

