from django.shortcuts import render

# Create your views here.
def home(request):
	return render(request, 'dashmin/index.html')
def index(request):
	return render(request, 'dashmin/index.html')	
def button(request):
	return render(request, 'dashmin/button.html')	
def error_404(request):
	return render(request, 'dashmin/404.html')	
def blank(request):
	return render(request, 'dashmin/blank.html')
def chart(request):
	return render(request, 'dashmin/chart.html')	
def element(request):
	return render(request, 'dashmin/element.html')	
def form(request):
	return render(request, 'dashmin/form.html')	
def table(request):
	return render(request, 'dashmin/table.html')	
def signin(request):
	return render(request, 'dashmin/signin.html')
def signup(request):
	return render(request, 'dashmin/signup.html')
def widget(request):
	return render(request, 'dashmin/widget.html')		
def typography(request):
	return render(request, 'dashmin/typography.html')						
						
						