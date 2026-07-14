from django.urls import path
from . import views

urlpatterns = [

    path('',views.home,name='home'),

    path('upload/',views.upload,name='upload'),

]
import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    text = ""

    pdf = fitz.open(pdf_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text