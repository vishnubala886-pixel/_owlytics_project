from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Freelancer, ChatMessage

def index(request): return render(request, 'myapp/index.html')
def home(request): return render(request, 'myapp/index.html')

def freelancer_register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number') # <--- NEW CONTACT PACKET
        portfolio = request.POST.get('portfolio')
        role = request.POST.get('role')
        experience = request.POST.get('experience')
        available_timing = request.POST.get('available_timing') # <--- NEW TIMING PACKET
        skills = request.POST.get('skills', '')
        
        profile_pic = request.FILES.get('profile_pic')
        banner_pic = request.FILES.get('banner_pic')
        try:
            Freelancer.objects.create(
                name=name, email=email, phone_number=phone_number, portfolio=portfolio, 
                role=role, experience=experience, available_timing=available_timing, 
                skills=skills, profile_pic=profile_pic, banner_pic=banner_pic
            )
            return JsonResponse({'status': 'success', 'message': 'Successfully Registered!'})
        except Exception as e: return JsonResponse({'status': 'error', 'message': str(e)})
    return render(request, 'myapp/freelancer.html')

def freelancers_dashboard(request):
    all_freelancers = Freelancer.objects.all().order_by('-created_at')
    return render(request, 'myapp/freelancers_dashboard.html', {'freelancers': all_freelancers})

def freelancer_profile(request, pk):
    freelancer = get_object_or_404(Freelancer, pk=pk)
    return render(request, 'myapp/freelancer_profile.html', {'freelancer': freelancer})

def owlytics_chat_page(request): return render(request, 'myapp/chat.html')
def admin_chat_dashboard_view(request): return render(request, 'myapp/admin_chat.html')

def send_chat_message(request):
    if request.method == "POST":
        message_text = request.POST.get('message_text', '').strip()
        freelancer_name = request.POST.get('freelancer_name', '').strip()
        is_admin = request.POST.get('is_admin', 'false') == 'true'
        msg_id = request.POST.get('msg_id', None)
        
        if is_admin and msg_id:
            msg = get_object_or_404(ChatMessage, id=msg_id)
            msg.admin_reply = message_text
            msg.save()
            return JsonResponse({'status': 'success', 'message': 'Reply updated!'})
            
        if is_admin and freelancer_name and message_text:
            formatted_text = f"[To Freelancer: {freelancer_name}] -> "
            last_msg = ChatMessage.objects.filter(user_message__startswith=formatted_text).order_by('-created_at').first()
            if last_msg:
                last_msg.admin_reply = message_text
                last_msg.save()
            else:
                ChatMessage.objects.create(user_message=f"{formatted_text}[Initial Admin Note]", admin_reply=message_text)
            return JsonResponse({'status': 'success', 'message': 'Reply sent!'})
            
        if message_text and freelancer_name:
            formatted_text = f"[To Freelancer: {freelancer_name}] -> {message_text}"
            ChatMessage.objects.create(user_message=formatted_text)
            return JsonResponse({'status': 'success', 'message': 'Message saved!'})
        return JsonResponse({'status': 'error', 'message': 'Invalid parameters.'})

def get_chat_messages(request):
    freelancer_name = request.GET.get('freelancer_name', '').strip()
    messages = ChatMessage.objects.all().order_by('created_at')
    chat_list = []
    prefix = f"[To Freelancer: {freelancer_name}] ->"
    for m in messages:
        if m.user_message.startswith(prefix):
            chat_list.append({'id': m.id, 'user_message': m.user_message.replace(prefix, "").strip(), 'admin_reply': m.admin_reply, 'time': m.created_at.strftime('%I:%M %p')})
    return JsonResponse({'status': 'success', 'chats': chat_list})

def get_admin_chat_threads(request):
    freelancers = Freelancer.objects.all().order_by('name')
    threads = []
    for f in freelancers:
        prefix = f"[To Freelancer: {f.name}] ->"
        last_chat = ChatMessage.objects.filter(user_message__startswith=prefix).order_by('-created_at').first()
        latest_text = "No messages yet"
        if last_chat:
            latest_text = last_chat.user_message.replace(prefix, "").strip()
            if latest_text == "[Initial Admin Note]": latest_text = f"You: {last_chat.admin_reply}"
        threads.append({'freelancer_name': f.name, 'role': f.role, 'latest_msg': latest_text})
    return JsonResponse({'status': 'success', 'threads': threads})

def freelancer_list_view(request):
    password = request.POST.get('password')
    correct_password = "OWLYTICS@2026"
    context = {'access': False}
    if request.method == "POST":
        if password == correct_password:
            context = {'freelancers': Freelancer.objects.all().order_by('-created_at'), 'chat_messages': ChatMessage.objects.all().order_by('-created_at'), 'access': True}
        else: context = {'error': 'Invalid Password!', 'access': False}
    return render(request, 'myapp/freelancer_list.html', context)

def edit_freelancer(request, pk):
    f = get_object_or_404(Freelancer, pk=pk)
    if request.method == "POST":
        f.name = request.POST.get('name')
        f.email = request.POST.get('email')
        f.phone_number = request.POST.get('phone_number') # <--- ADMIN EDIT SYNC
        f.role = request.POST.get('role')
        f.experience = request.POST.get('experience')
        f.skills = request.POST.get('skills')
        f.available_timing = request.POST.get('available_timing') # <--- ADMIN EDIT SYNC
        if 'profile_pic' in request.FILES: f.profile_pic = request.FILES['profile_pic']
        if 'banner_pic' in request.FILES: f.banner_pic = request.FILES['banner_pic']
        f.save()
        return redirect('freelancer_list')
    return render(request, 'myapp/edit_freelancer.html', {'f': f})

def delete_freelancer(request, pk):
    if request.method == "POST": get_object_or_404(Freelancer, pk=pk).delete()
    return redirect('freelancer_list')