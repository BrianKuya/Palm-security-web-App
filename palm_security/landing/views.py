from django.shortcuts import render

# Create your views here.


def palm_dashboard_page(request):
    template = 'clientdashboard.html'

    return render(request, template)

from django.contrib.auth import authenticate, login
from django.contrib import messages
def palm_login_page(request):
    if request.method == 'POST':
        email = request.POST.get('username')  # Use "username" as the input field for email
        password = request.POST.get('password')

        # Authenticate user
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('palm_dashboard_page')  # Redirect to a home or dashboard page
        else:
            messages.error(request, "Invalid email or password.")
            return redirect('palm_login_page')  # Redirect back to the login page

    return render(request, 'login.html')


from django.http import JsonResponse
from .models import ContactMessage

def palm_landing_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if name and email and subject and message:
            # Save the data to the database
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            return JsonResponse({'status': 'success', 'message': 'Your message has been sent. Thank you!'})
        else:
            return JsonResponse({'status': 'error', 'message': 'Please fill all fields.'})
    return render(request, 'index.html')


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def palm_register_page(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('palm_login_page')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('palm_login_page')

        # Create the user
        user = User.objects.create_user(
            username=email,  # Use email as the username
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        messages.success(request, "User registered successfully!")
        return redirect('palm_login_page')  # Redirect to the same page or a success page

    return render(request, 'register.html')


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate user
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_superuser:  # Check if the user is a superuser
            login(request, user)
            messages.success(request, "Logged in successfully as Super Admin!")
            return redirect('superadmin_dashboard')  # Redirect to the super admin dashboard
        elif user is not None and not user.is_superuser:
            messages.error(request, "You do not have Super Admin privileges.")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'adminlogin.html')


from django.contrib.auth.decorators import login_required, user_passes_test

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
# Helper function to restrict access to superusers
def is_superuser(user):
    return user.is_superuser

from django.db.models import Count

@login_required
@user_passes_test(is_superuser)
def superadmin_dashboard_view(request):
    total_services = Service.objects.count()

    # Active services (assuming 'Active' status or similar criteria, modify as necessary)
    active_services = Service.objects.count()

    # Total service requests
    total_requests = ServiceRequest.objects.count()

    # Pending service requests
    pending_requests = ServiceRequest.objects.filter(status='Pending').count()

    status_counts = ServiceRequest.objects.values('status').annotate(count=Count('status'))
    status_data = {status['status']: status['count'] for status in status_counts}

    context = {
        'total_services': total_services,
        'active_services': active_services,
        'total_requests': total_requests,
        'pending_requests': pending_requests,
        'status_data': status_data,  # Data for the pie chart
    }
    return render(request, 'admindashboard.html', context)


from django.contrib.auth import logout
from django.shortcuts import redirect

def admin_logout_view(request):
    logout(request)  # Logs out the user
    return redirect('admin_login')  # Redirect to the admin login page

from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)  # Logs out the user
    return redirect('palm_login_page')  # Redirect to the admin login page


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from .models import Service
from .forms import ServiceForm

# Check if the user is an admin
def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
def service_list(request):
    services = Service.objects.all()
    return render(request, 'service_list.html', {'services': services})

@user_passes_test(is_admin)
def service_create(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_service_list')
    else:
        form = ServiceForm()
    return render(request, 'service_form.html', {'form': form})

@user_passes_test(is_admin)
def service_edit(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('admin_service_list')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'service_form.html', {'form': form})

def clientmanagement(request):
    users = User.objects.filter(is_superuser=False)
    template = 'clientmanagement.html'
    return render(request, template,{'users':users})



from django.shortcuts import render, redirect
from .forms import ServiceForm

def adminservicerequest(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)  # Include request.FILES for file upload
        if form.is_valid():
            form.save()
            return redirect('adminservicerequest')  # Redirect to a service list page (update this as needed)
    else:
        form = ServiceForm()
    return render(request, 'adminservicerequest.html', {'form': form})

def service_grid(request):
    services = Service.objects.all()
    return render(request, 'service_grid.html', {'services': services})

from django.utils.timezone import now

def servicedetail(request, service_id):
    services = Service.objects.all()    
    service = Service.objects.get(id=service_id)
    
    # Fetch requests with status 'Approved'
    approved_requests = ServiceRequest.objects.filter(service=service, status='Approved')
    current_date = now().date()
    ongoing_requests = approved_requests.filter(request_date__date=current_date)
    expired_requests = approved_requests.filter(request_date__date__lt=current_date)



    return render(
        request,
        'servicedetail.html',
        {
            'services': services,
            'service': service,
            'approved_requests': approved_requests,
            'ongoing_requests': ongoing_requests,
            'expired_requests': expired_requests,
        },
    )
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils.timezone import now
from django.core.paginator import Paginator
from .models import Service, ServiceRequest
import logging

logger = logging.getLogger(__name__)

@login_required
def service_details(request, service_id):
    # Fetch the service object
    service = get_object_or_404(Service, id=service_id)

    # Fetch service requests based on their status
    pending_requests = ServiceRequest.objects.filter(service=service, status='Pending')
    approved_requests = ServiceRequest.objects.filter(service=service, status='Approved')

    # Date-based filtering for ongoing and expired requests
    current_date = now().date()
    ongoing_requests = approved_requests.filter(date=current_date)
    expired_requests = approved_requests.filter(date__lt=current_date)

    # Paginate approved requests (10 per page)
    paginator = Paginator(approved_requests, 10)
    page_number = request.GET.get('page')
    approved_requests = paginator.get_page(page_number)

    # Handle POST request to update status
    if request.method == "POST":
        request_id = request.POST.get("request_id")
        logger.debug(f"Received request_id: {request_id}")

        if not request_id or not request_id.isdigit():
            messages.error(request, "Invalid request ID. Please try again.")
            return redirect('service_detail', service_id=service_id)

        try:
            with transaction.atomic():
                # Fetch the specific service request (ensuring it's still pending)
                service_request = ServiceRequest.objects.select_for_update().get(
                    id=request_id, service=service, status="Pending"
                )
                logger.debug(f"Service request found: {service_request}")

                # Update status to Approved
                service_request.status = "Approved"
                service_request.save()

                # Success message
                messages.success(request, f"Request by {service_request.user.username} has been successfully approved.")
                logger.info(f"Service request ID {request_id} status updated to Approved.")
        except ServiceRequest.DoesNotExist:
            # Handle the case where the request does not exist or is not in Pending status
            messages.error(request, "Failed to approve the request. It may no longer exist or has already been processed.")
            logger.error(f"ServiceRequest with ID {request_id} not found or not in Pending status.")
        except Exception as e:
            # Log and display any unexpected errors
            messages.error(request, "An unexpected error occurred while processing the request.")
            logger.exception(f"Error while approving service request ID {request_id}: {e}")

        return redirect('service_detail', service_id=service_id)

    # Pass the data to the template
    context = {
        "service": service,
        "pending_requests": pending_requests,
        "approved_requests": approved_requests,
        'ongoing_requests': ongoing_requests,
        'expired_requests': expired_requests,
    }
    return render(request, "service_detail.html", context)




from django.shortcuts import render, redirect
from .forms import WorkerForm

def register_worker(request):
    if request.method == 'POST':
        form = WorkerForm(request.POST)
        if form.is_valid():
            form.save()  # Save the worker to the database
            return redirect('staffmanagement')  # Redirect to a worker list or success page
    else:
        form = WorkerForm()

    return render(request, 'addstaff.html', {'form': form})

from .models import Workers

def worker_list(request):
    workers = Workers.objects.all()
    return render(request, 'worker_list.html', {'workers': workers})

def staffmanagement(request):
    workers = Workers.objects.all()
    return render(request, 'staffmanagement.html', {'workers': workers})


from django.shortcuts import render, redirect, get_object_or_404
from .models import Service, ServiceRequest
from .forms import ServiceRequestForm
from django.contrib.auth.decorators import login_required

@login_required
def service_list(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'servicelist.html', {'services': services})

@login_required
def request_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    pending_requests = ServiceRequest.objects.filter(service=service, status='Pending')
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            service_request = form.save(commit=False)
            service_request.user = request.user
            service_request.service = service
            service_request.save()
            return redirect('service_list')
    else:
        form = ServiceRequestForm()
    return render(request, 'request_service.html', {'form': form, 'service': service,'pending_requests': pending_requests})

def clientservicelogs(request):
    pending_requests = ServiceRequest.objects.filter(user=request.user, status='Pending').order_by('-request_date')
    return render(request,'clientservicelogs_pending.html', {'pending_requests': pending_requests})


from django.utils.timezone import now, timedelta
from django.shortcuts import render
from .models import ServiceRequest

def ongoing_requests(request):
    current_time = now()

    # Fetch all ongoing requests
    ongoing_requests = ServiceRequest.objects.filter(
        status='Approved',  # Ensure it's approved or suitable for ongoing
        date__lte=current_time.date(),  # Start date is today or earlier
        time__lte=current_time.time(),  # Start time is now or earlier
    ).exclude(
        date=current_time.date(),  # Exclude if current date and time exceed duration
        time__lt=(current_time - timedelta(hours=1)).time()  # Adjust duration logic as needed
    )

    return render(
        request,
        'client_ongoing_requests.html',  # Your HTML template
        {
            'ongoing_requests': ongoing_requests,
        },
    )


from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def delete_user(request, user_id):
    if request.method == "POST":
        user = get_object_or_404(User, id=user_id)
        user.delete()
        messages.success(request, "User deleted successfully.")
    return redirect('clientmanagement')  # Replace 'user_list' with the name of your users page view



from django.shortcuts import render, get_object_or_404, redirect
from .models import Workers  # Replace with your model name
from .forms import WorkerForm  # Replace with your form for editing

def edit_worker(request, worker_id):
    worker = get_object_or_404(Workers, id=worker_id)
    if request.method == "POST":
        form = WorkerForm(request.POST, instance=worker)
        if form.is_valid():
            form.save()
            return redirect('staffmanagement')  # Replace with your worker list view name
    else:
        form = WorkerForm(instance=worker)
    return render(request, 'edit_worker.html', {'form': form})


from django.shortcuts import get_object_or_404, redirect
from .models import Workers  # Replace with your model name

def delete_worker(request, worker_id):
    if request.method == "POST":
        worker = get_object_or_404(Workers, id=worker_id)
        worker.delete()
        return redirect('staffmanagement')  # Replace with your worker list view name


from django.shortcuts import render, get_object_or_404, redirect
from .models import Service  # Replace with your service model
from .forms import ServiceForm  # Replace with your form for editing service

def edit_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    if request.method == "POST":
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('service_grid')  # Replace with your service list view name
    else:
        form = ServiceForm(instance=service)
    return render(request, 'edit_service.html', {'form': form, 'service': service})

from django.shortcuts import get_object_or_404, redirect
from .models import Service  # Replace with your service model

def delete_service(request, service_id):
    if request.method == "POST":
        service = get_object_or_404(Service, id=service_id)
        service.delete()
        return redirect('service_grid')  # Replace with your service list view name


from django.utils.timezone import now
from django.shortcuts import render
from .models import ServiceRequest

def user_approved_requests(request):
    # Get current user
    user = request.user

    # Fetch approved requests for the logged-in user
    approved_requests = ServiceRequest.objects.filter(user=user, status='Approved')

    return render(
        request,
        'user_approved_requests.html',
        {
            'approved_requests': approved_requests,
        },
    )

def user_completed_requests(request):
    # Get current user
    user = request.user
    current_date = now().date()
    current_time = now()

    # Fetch completed requests for the logged-in user
    completed_requests = ServiceRequest.objects.filter(
        user=user,
        status='Approved',
    ).filter(
        date__lt=current_date  # Past date
    ) | ServiceRequest.objects.filter(
        user=user,
        status='Approved',
        date=current_date,
        time__lt=current_time.time()  # Today's date but past time
    )

    return render(
        request,
        'user_completed_requests.html',
        {
            'completed_requests': completed_requests,
        },
    )
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
import json
from .models import Workers  # Correct model name

def update_worker(request, worker_id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            worker = get_object_or_404(Workers, pk=worker_id)

            # Example updates — adjust to match your actual fields
            if 'name' in data:
                worker.name = data['name']
            if 'email' in data:
                worker.email = data['email']
            if 'phone' in data:
                worker.phone = data['phone']
            if 'role' in data:
                worker.role = data['role']

            worker.save()
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)

    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=405)




