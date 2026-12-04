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
    'anagharanade11@gmail.com',
    'drritaamabavata@yahoo.in',
    'drritaambavata@yahoo.in',
    'kale.vaibhav1998@gmail.com',
'aswathyekm007@gmail.com',
'kachhia2208@gmail.com',
'yukta.kapadia1212@gmail.com',
'siddhimakadiya018@gmail.com',
'dr.navyashree07@gmail.com',
'santoshkumarmatapathi17@gmail.com',
'swathi@ramaswamy.net',
'gowthamirowthula@gmail.com',
'monikasinghchauhan09@gmail.com',
'mayuridhoran@gmail.com',
'08jenfer1999@gmail.com',
'brundabru401@gmail.com',
'mohammedreehan.1999@gmail.com',
'dipaliagrawal1999@gmail.com',
'meetvansola03603@gmail.com',
'archi160900@gmail.com',
'drharshalnakum@gmail.com',
'pjahnavi2611@gmail.com',
'rishitha.tilak05@gmail.com',
'bangreyashaskn1999@gmail.com',
'neelavatip230@gmail.com',
'vasudhasreddy79@gmail.com',
'gasha337@gmail.com',
'shubhampolawar12@gmail.com',
'pratibhachannayyanavar@gmail.com',
'shashankkotian835@gmail.com',
'revaathyrevz@gmail.com',
'surajkrishna2012@gmail.com',
'harshithaby99@gmail.com',
'pracheec5642@gmail.com',
'prajupawar2018@gmail.com',
'gauravrahangdale96@gmail.com',
'drsayali27rajderkar@gmail.com',
'Sairozkhan97@gmail.com',
'shivanivishw01099@gmail.com',
'navikolhe213@gmail.com',
'yashlohakare0123@gmail.com',
'pratikshakadam170@gmail.com',
'smcww2296@gmail.com',
'chetanya1212@gmail.com',
'vandanakv395@gmail.com',
'kubdeashwini11@gmail.com',
'bhaktimeru@gmail.com',
'bhagyashreeadaki1992@gmail.com',
'vismayasunilk@gmail.com',
'priyabiradar1903@gmail.com',
'flowyanson@gmail.com',
'pallu.ps60@gmail.com',
'yrai.damoh@gmail.com',
'pranavgupta204@gmail.com',
'simaranmahendrasingh@gmail.com',
'btchandru150499@gmail.com',
'anjuzpc@gmail.com',
'rakhimedayil@gmail.com',
'aishwaryamsp1@gmail.com',
'vddineshrathod@gmail.com',
'sunilpatil26399@gmail.com',
'sushyapawar29@gmail.com',
'komalwadje21@gmail.com',
'vaishnavighawat1998@gmail.com',
'drpriyam98@gmail.com',
'sidbhujbal99@gmail.com',
'sjamale221099@gmail.com',
'rajputpragati77@gmail.com',
'swaritakothari@gmail.com',
'riddhi.jain@pg.sgrayurved.edu.in',
'shalinibrm26@gmail.com',
'sethulakshmi31@gmail.com',
'vishwanathsr91@gmail.com',
'yadav91799@gmail.com',
'saisiddha7@gmail.com',
'ranjithavakkalad@gmail.com',
'shripriyamutalik@gmail.com',
'kmeghana414@gmail.com',
'sayyedniza546@gmail.com',
'madhura.shirsat707@gmail.com',
'subodhchari12@gmail.com',
'vaishalinagpure480@gmail.com',
'syrbhargav@gmail.com',
'drprasadbharambe@gmail.com',
'biradarkrutika@gmail.com',
'balramgupta303@gmail.com',
'farzeenafz@gmail.com',
'dramhaseeb@gmail.com',
'rosepaulson987@gmail.com',
'shafeequlr@gmail.com',
'hsallur@gmail.com',
'abhi.hosamani@gmail.com',
'saisreenija25@gmail.com',
'karankumaroct3@gmail.com',
'pavanskota@gmail.com',
'priyankapinkys1998@gmail.com',
'monalikeni29@gmail.com',
'sawantritu65@gmail.com',
'pranalibhopi8@gmail.com',
'shettymc@gmail.com',
'akshayavijaypawar@gmail.com',
'jadhavpriya034@gmail.com',
'dhurgamp@gmail.com',
'rasheemusmani02832@gmail.com',
'ejinakhan@gmail.com',
'am.ay.p3kba24041@ay.students.amrita.edu',
'sreedevi94kv@gmail.com',
'drsreelakshmik609@gmail.com',
'swarnimamanedeshmukh@gmail.com',
'adwaitmurkute@gmail.com',
'rewatisuryawanshi934@gmail.com',
'omkarsalokhe46385@gmail.com',
'naiknishanth@gmail.com',
'aiswaryapulickal321@gmail.com',
'harithapk95@gmail.com',
'anushas23376@gmail.com',
'pradnyaw010@gmail.com',
'shahhiten937@gmail.com',
'ahireprathamesh1998@gmail.com',
'kakdeshital25598@gmail.com',
'sagargopalpatil12@gmail.com',
'vatsalsurati02@gmail.com',
'shubhangiagrawal387@gmail.com',
'9926086745k@gmail.com',
'priyatapatel2@gmail.com',
'gunjanjain2510@gmail.com',
'dr.shrutitomar1997@gmail.com',
'ravalankita99@gmail.com',
'rashmi3manker@gmail.com',
'saumya19999@gmail.com',
'shreyakamble900@gmail.com',
'madhurapalode1999@gmail.com',
'sonivaishnavi3@gmail.com',
'my081999@gmail.com',
'pinkysudi9@gmail.com',
'petlurpooja@gmail.com',
'apparaopatil6@gmail.com',
'gupta.akshat123@gmail.com',
'abhiramiajith99@gmail.com',
'surakshapoojary3@gmail.com',
'ajaykammardi0810@gmail.com',
'vaishnavivaishu026@gmail.com',
'vaidyamahan@gmail.com',
'sharika19dewan@gmail.com',
'shrinivassangolli04@gmail.com',
'sanjgowda1999@gmail.com',
'anumallikarjun3@gmail.com',
'mandarashetty5@gmail.com',
'lugadeshubhamramesh@gmail.com',
'shrunaliyghule@gmail.com',
'pur.tri.bams24@dypatil.edu',
'umore.um12@gmail.com',
'rupalikhiste1998913@gmail.com',
'sunilsarode97017@gmail.com',
'vaishnavipotkatare@gmail.com',
'salunkheshrutika.02@gmail.com',
'ahirebhagyashri96@gmail.com',
'amrutamali74@gmail.com',
'savitadudi.ndch@gmail.com',
'namitagpawar47@gmail.com',
'hemantswami0311@gmail.com',
'dhaval3r.dr@gmail.com',
'jahanveegautam1998@gmail.com',
'anjalimeena1510@gmail.com',
'harshadakakade99@gmail.com',
'nidhivaidya2000@rediffmail.com',
'madhusmitadevi2012@gmail.com',
'manasaveena330@gmail.com',
'monikayadav1128@gmail.com',
'reachgopinathpatgar@gmail.com',
'niralivaghela.1999@gmail.com',
'kahadanechetan2016@gmail.com',
'manishgupta321998@gmail.com',
'shrinivassangolli04@gmail.com',
'sanjgowda1999@gmail.com',
'anumallikarjun3@gmail.com',
'mandarashetty5@gmail.com',
'lugadeshubhamramesh@gmail.com',
'komalwadekar9999@gmail.com',
'archanasanathanan001@gmail.com',
'nivyakr1997@gmail.com',
'amoghprabhu16@gmail.com',
'jadhavajay1412@gmail.com',
'pawarpuja0009@gmail.com',
'namijais09@gmail.com',
'12neha.dubey12@gmail.com',
'heenaaskushre2607@gmail.com',
'deepa91bunker@gmail.com',
'sshubhanjali22@gmail.com',
'silshasivasankaran@gmail.com',
'swathisaarang@gmail.com',
'liyaelias.14@gmail.com',
'drashruthisree@gmail.com',
'gauravambekar9867@gmail.com',
'shraddhaha123@gmail.com',
'chikatenilesh26@gmail.com',
'praga9975@gmail.com',
'truptiangre99@gmail.com',
'drshwetapathe@gmail.com',
'himanshirahangdale1998@gmail.com',
'khobragadehimani2204@gmail.com',
'shrunaliyghule@gmail.com',
'pur.tri.bams24@dypatil.edu',
'umore.um12@gmail.com',
'rupalikhiste1998913@gmail.com',
'vigneshvalli99@gmail.com',
'sukeshinisarikadar123@gmail.com',
'tejaswini.h997@gmail.com',
'allahayubarshad@gmail.com',
'prashanttg143@gmail.com',
'supreethanatraj123@gmail.com',
'drrushijohare@gmail.com',
'darshankangad1111@gmail.com',
'meetshiroya1213@gmail.com',
'babhravipandey@gmail.com',
'priyagupta7534@gmail.com',
'pandeyishi60@gmail.com',
'aayushichoudhary563@gmail.com',
'panwaravantika596@gmail.com',
'ssmamde@gmail.com',
'divyanshu.pant7@gmail.com',
'shiwangisoni17@gmail.com',
'sharmapappulal1506@gmail.com',
'inukhyalia@gmail.com',
'jayshreetak5@gmail.com',
'bhattotias@gmail.com',
'neelamkumawat0101@gmail.com',
'drsandeshkhandizod@gmail.com',
'ritikabanga196@gmail.com',
'nitihooda83989@gmail.com',
'nikita.yadav182@gmail.com',
'nk73573@gmail.com',
'pankajdahiya1999@gmail.com',
'dahiyashubham218@gmail.com',
'neeru.batra.12345@gmail.com',
'madhusmitadevi2012@gmail.com',
'manasaveena330@gmail.com',
'monikayadav1128@gmail.com',
'reachgopinathpatgar@gmail.com',
'niralivaghela.1999@gmail.com',
'kahadanechetan2016@gmail.com',
'manishgupta321998@gmail.com',
'ranigoudru7670@gmail.com',
'arunkumargb48@gmail.com',
'anuamasti@gmail.com',
'tejasreebudarapu@gmail.com',
'boinisupriya12@gmail.com',
'kamanipavankumar5@gmail.com',
'Bairajesh35@gmail.com',
'poojakeerthana.b@gmail.com',
'sanjananagar454@gmail.com',
'radhe040699@gmail.com',
'ritikayogi1805@gmail.com',
'snehay9145@gmail.com',
'shraddhasavaj61@gmail.com',
'shamashetty18@gmail.com',
'shivub1999@gmail.com',
'majumderg.499@gmail.com',
'sowjunaidu1998@gmail.com',
'akshumakkannavar@gmail.com',
'ramyasarasu@gmail.com',
'sruthikunaparaju95@gmail.com',
'shreyasrinivas711@gmail.com',
'akshataihalli1@gmail.com',
'amanfarooqui11016@gmail.com',
'rubabchaudhary86@gmail.com',
'chanchalsharma376@gmail.com',
'supriyasingh1612@gmail.com',
'sawrateadinath5@gmail.com',
'piyushamohare5@gmail.com',
'surekharaut441@gmail.com',
'mantasha917@gmail.com',
'vijayalaxmihingmire28@gmail.com',
'shrutikavyawhare0904@gmail.com',
'arya98lekshmi@gmail.com',
'drneethuspillai@gmail.com',
'revathyraveendran2403@gmail.com',
'anjalichandrananju@gmail.com',
'aswathyrsk97@gmail.com',
'drhariniayurveda@gmail.com',
'shravanipohane29@gmail.com',
'walkesamruddhi@gmail.com',
'kendremitalee@gmail.com',
'pranjalisuryawanshi21@gmail.com',
'snehalmetangale29@gmail.com',
'gitanjalipatidar1998@gmail.com',
'kajalppatel849@gmail.com',
'jhnavi8.1@gmail.com',
'jagrutibhokan8@gmail.com',
'shekhartaware99@gmail.com',
'mayuri.n.sangle13@gmail.com',
'tejugholap99@gmail.com',
'amanfarooqui11016@gmail.com',
'rubabchaudhary86@gmail.com',
'ayurvedaathome24@gmail.com',
'meghachikkoppa@gmail.com',
'sopanathshastree@gmail.com',
'khuhi203@gmail.com',
'sweety3316@gmail.com',
'pj2951998@gmail.com',
'riyavashani1708@gmail.com',
'kritikaojha1092@gmail.com',
'gursimransinghjohal@gmail.com',
'priyakhairnar3642@gmail.com',
'satuniyarinkal@gmail.com',
'jyotihparmar2@gmail.com',
'mandera.sachi99@gmail.com',
'Shrutigh13@gmail.com',
'girase.snehal.srg178@gmail.com',
'supriyasingh1612@gmail.com',
'sawrateadinath5@gmail.com',
'piyushamohare5@gmail.com',
'surekharaut441@gmail.com',
'mantasha917@gmail.com',
'smriti.chaudhary.90@gmail.com',
'dhillonarshdeep92@gmail.com',
'joshiaaditya12@gmail.com',
'onkarpawar123456789@gmail.com',
'namratamatoliya17@gmail.com',
'725khokalesanika@gmail.com',
'194mpb@gmail.com',
'walkesamruddhi@gmail.com',
'gspatil240496@gmail.com',
'choudharyaarzoo439@gmail.com',
'gitanjalipatidar1998@gmail.com',
'kajalppatel849@gmail.com',
'jhnavi8.1@gmail.com',
'jagrutibhokan8@gmail.com',
'arya98lekshmi@gmail.com',
'tejaspranami17500@gmail.com',
'toshipatidar123@gmail.com',
'vinayakasn9607@gmail.com',
'drreshmakrishnadas23@gmail.com',
'shilpadeveraj1@gmail.com',
'akashchavanac4141@gmail.com',
'techanirudh27@gmail.com',
'atulsharmaksj@gmail.com',
'iamakritigupta5158@gmail.com',
'drsagarchilad@gmail.com',
'smriti.chaudhary.90@gmail.com',
'dhillonarshdeep92@gmail.com',
'dranushka03@gmail.com',
'akshitawalia2409@gmail.com',
'saakshi.thakur.7@gmail.com',
'palikasharma06@gmail.com',
'Kumari1kanchan@gmail.com',
'joshiaaditya12@gmail.com',
'onkarpawar123456789@gmail.com',
'namratamatoliya17@gmail.com',
'725khokalesanika@gmail.com',
'194mpb@gmail.com',
'samruddhi2706@gmail.com',
'vanjariritesh101@gmail.com',
'gspatil240496@gmail.com',
'ruchikathapak@gmail.com',
'burghatevaishanvi1999@gmail.com',
'sreejanarthanan1998@gmail.com',
'muskanbajaj1004@gmail.com',
'gothideepika111@gmail.com',
'sbsalalkar96@gmail.com',
'jaytigala2000@gmail.com',
'bhakare.rachana30@gmail.com',
'bhosalerani85@gmail.com',
'utkarshadandale@gmail.com',
'bhaktimane453@gmail.com',
'shitaljraj26@gmail.com',
'vspatil525@gmail.com',
'nilampawar261999@gmail.com',
'dipalirenkuntwar@gmail.com',
'nikhilmundada1999@gmail.com',
'143singhshivi@gmail.com',
'poorvagogate0401@gmail.com',
'nikitachan30april@gmail.com',
'nb212642nb@gmail.com',
'kalyanishinde200@yahoo.com',
'natashafrens1998@gmail.com',
'vj25101999@gmail.com',
'godareenagu123@gmail.com',
'mitpatel2671@gmail.con',
'dhaneshwar2801@gmail.com',
'nimishhardikar43@gmail.com',
'rl.murapala@gmail.com',
'divya3050gupta@gmail.com',
'brundabru401@gmail.com',
'alfadonis5@gmail.com',
'sreejanarthanan1998@gmail.com',
'arvinder99dr@gmail.com',
'vaghasiyarakshita7@gmail.com',
'hinachaudhary@gmail.com',
'gitunakadeo6@gmail.com',
'thummarkrishna85@gmail.com',
'krunalvadher32@gmail.com',
'suryawanshiss2000@gmail.com',
'jethava1999@gmail.com',
'vishakhakaple16@gmail.com',
'jyotsanachauhan12@gmail.com',
'drnidhi459@gmail.com',
'pratibhabampal@gmail.com',
'richasingh19972002@gmail.com',
'drdisha4499@gmail.com',
'pratibhaparate3698@gmail.com',
'anumapari000@gmail.com',
'sahanasreya@gmail.com',
'aishwaryab1218@gmail.com',
'shripriyamutalik@gmail.com',
'vishalmuchhadiya14@gmail.com',
'ahlawatnavneet0509@gmail.com',
'happypatel1309.hm@gmail.com',
'satasiyadhruti09@gmail.com',
'goelanshika1997@gmail.com',
'drakrao2000@gmail.com',
'drsanathayurvaidya@gmail.com',
'goelanshika1997@gmail.com',
'anumapari000@gmail.com',
'varshita.naik@gmail.com',
'shraddhabolinge92@gmail.com',
'dr.vaibhav.aiia1111@gmail.com',
'sameerdaharwalsam@gmail.com',
 'sd5139805@gmail.com',
 'nehashingote7@gmail.com',
 'aaryasreekanth89@gmail.com',
 'priyankasalvi191380@gmail.com',





       





        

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

    allowed_emails = ["rinkikataria25@gmail.com",
"priyankasalvi191380@gmail.com",
"dr.milindchatrabhuji@gmail.com",
"dr.divyadeva3@gmail.com",
"drpriya.choudhary06@gmail.com",
"dr.lekshmy83@gmail.com",
"drswathi@sjsach.org.in",
"drdvhange@gmail.com",
"drmanishbhoyar@gmail.com",
"vijayalakshmiasundi26@gmail.com",
"kalpu.gholap@gmail.com",
"dr.prashantpatil17@gmail.com",
"drpriya.choudhary06@gmail.com",
"vinu2966@gmail.com",
"laxmi.metri670@gmail.com",
"rekhamparmar11@gmail.com",
"pratibhaparate3698@gmail.com",
"anumapari000@gmail.com",
"sahanasreya@gmail.com",
"aishwaryab1218@gmail.com",
"shripriyamutalik@gmail.com",
"vishalmuchhadiya14@gmail.com",
"ahlawatnavneet0509@gmail.com",
"happypatel1309.hm@gmail.com",
"satasiyadhruti09@gmail.com",
"kiranasdm@gmail.com",
"drnamratajoshi@gmail.com",
"dharkar.nilima07@gmail.com",
"anoop.kulkarni9@gmail.com",
"vinu2966@gmail.com",
"goelanshika1997@gmail.com",
"drbhapilsharma@gmail.com",
"kalpu.gholap@gmail.com",
"dr.milindchatrabhuji@gmail.com",
"dr.divyadeva3@gmail.com",
"dr.lekshmy83@gmail.com",
"drswathi@sjsach.org.in",
"drdvhange@gmail.com",
"drnita6@gmail.com",
"drmanishbhoyar@gmail.com",
"drbhapilsharma@gmail.com",
"shailajaramkumar69@gmail.com",
"dr.jayashrideshmukh@gmail.com",
"anujak1486@gmail.com",
"drakrao2000@gmail.com",
"drsanathayurvaidya@gmail.com",
"goelanshika1997@gmail.com",
"anumapari000@gmail.com",
"karkaremr@gmail.com",
"amitavalaskar@gmail.com",
"amitjupasani@gmail.com",
"dr.vaishalid@gmail.com",
"swati.gadgil@bharatividyapeeth.edu",
"nehashingote7@gmail.com",

]


    if request.method == 'POST':
        form1 = CreateUserForm(request.POST)
        form2 = RegistrationForm(request.POST)

        if form1.is_valid() and form2.is_valid():

            email = form1.cleaned_data.get('email')
            if email not in allowed_emails:
                messages.error(request, 'You are not authorized to register.')
                context = {'form1': form1, 'form2': form2}
                return render(request, 'register.html', context)
            if User.objects.filter(email=email).exists():
                messages.error(request, 'Email already exists')
                context = {'form1': form1, 'form2': form2}
                return render(request, 'register.html', context)
            user = form1.save(commit=False)
            user.save()

            username = form1.cleaned_data.get('username')
            auth1 = form2.save(commit=False)
            auth1.User_ID = user
            auth1.Email_ID = user.email
            auth1.save()
            register = Registration.objects.get(User_ID=user)
            role = register.Role
            group1 = Group.objects.get(name=role)
            group1.user_set.add(user)
            send_registration_confirmation(user.email)

            messages.success(
                request,
                'Account has been created for ' + username + 
                '. Registration confirmation email sent.'
            )

            return redirect('login')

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
    
    msg = MIMEText('Greetings, Thank you for the successful registration in CCRAS PG-STAR (Scheme for Training in Ayurveda Research for Post-Graduate Scholars) Session 04 .')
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

    msg = MIMEText(f'Dear {user_name},Thank you for applying in the CCRAS PG-STAR (Scheme for Training in Ayurveda Research for Post-Graduate Scholars) Session 04 for the PG admission batch 2024-25. Your PG STAR ID is {unique_id}.please use this ID in all your future communications. ''. ')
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
            send_Projectt_confirmation(email,user_name,unique_id)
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
               # Count reviewers
        reviewer_count = 0

        if reviewer1:
                reviewer_count += 1
        if reviewer2:
                reviewer_count += 1
        if reviewer3:
                reviewer_count += 1

                # Calculate average
        average_marks = 0
        if reviewer_count > 0:
            average_marks = total_marks / reviewer_count

                # Save average
            project.Total_Marks = average_marks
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
            return HttpResponse("<h2>The proposal has already been reviewed.</h2>")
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
    msg = MIMEText(f'Dear {user_name},\n\nYou have been assigned with the research proposal entitled "{project_title}" submitted by “PG-STAR ID {unique_id}” for review. It is kindly requested to evaluate the same within 7 days of receipt of the proposal. Please ensure that you submit your review at the earliest. Your prompt response in this regard will facilitate timely execution of the technical review.\n\nRegards,\nCCRAS PG-STAR Team')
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
            #if reviewer1_email and reviewer1_name:
            #   send_Assign_Project_confirmation(reviewer1_email, reviewer1_name, unique_id, project_title)
            #if reviewer2_email and reviewer2_name:
            #   send_Assign_Project_confirmation(reviewer2_email, reviewer2_name, unique_id, project_title)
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
    

