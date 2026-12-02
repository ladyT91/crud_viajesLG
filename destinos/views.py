from django.shortcuts import render, redirect, get_object_or_404
from .forms import DestinoForm, RegistroForm
from .models import Destino

from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
import datetime
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db.models import Q

# Create your views here.

@login_required
def create_destino(request):
    if request.method == 'POST':
        form = DestinoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('destinos_list')
    else:
        form = DestinoForm()
    return render(request, 'destinos/destinos_form.html', {'form':form})

def destinos_list(request):
    query = request.GET.get("q")
    if query:
        destinos = Destino.objects.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
        )
    else:
        destinos = Destino.objects.all()
    return render(request, 'destinos/destinos_list.html', {'destinos':destinos})

@login_required
def delete_destino(request, pk):
    destino = get_object_or_404(Destino, pk=pk)
    if request.method=='POST':
        destino.delete()
        return redirect('destinos_list')
    return render(request, 'destinos/destino_confirm_delete.html', {'destino':destino})

@login_required
def update_destino(request, pk):
    destino = get_object_or_404(Destino, pk=pk)
    if request.method=='POST':
        form = DestinoForm(request.POST, instance=destino)
        if form.is_valid():
            form.save()
            return redirect('destinos_list')
    else:
        form = DestinoForm(instance=destino)
    return render(request, 'destinos/destinos_form.html', {'form':form, 'destino':destino})

def generar_pdf_destino(request):
    response = HttpResponse(content_type= 'application/pdf')
    response['Content-Disposition'] = 'inline; filename= "destinos.pdf"'
    pdf = canvas.Canvas(response, pagesize=letter)
    pdf.setTitle("Reporte de destinos")

    width, height = letter
    pdf.setFont("Helvetica-Bold", 16)
    texto ="Lista de destinos"
    pdf.drawString(100, height-40, texto)

    # Encabezados de la tabla
    encabezados= ["Nombre", "Apellidos", "Fecha de nac."]
    x_inicial = 100
    y = height - 80
    pdf.setFont("Helvetica-Bold", 12)
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial+i * 150, y, encabezado)

    y-=10
    pdf.line(100, y, width-100, y)

    y-=20

    query = request.GET.get("q")
    if query:
        destinos = Destino.objects.filter(
            Q(nombre__icontains=query) | Q(apellidos__icontains=query)
        )
    else:
        destinos = Destino.objects.all()
    pdf.setFont("Helvetica", 12)
    for destino in destinos:
        pdf.drawString(100, y, destino.nombre)
        pdf.drawString(250, y, destino.apellidos)
        pdf.drawString(400, y, destino.fecha_nac.strftime("%d-%m-%Y"))

        y-=15

    fecha_generacion = datetime.date.today().strftime("%d-%m-%Y")
    pdf.drawString(30,20, f"Fecha de generación: {fecha_generacion}")
     
    pdf.showPage()
    pdf.save()
    return response

def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form':form})

def logout_view(request):
    logout(request)
    return redirect('login')

def index(request):
    return render(request, "destinos/index.html")