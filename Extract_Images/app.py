from flask import Flask,render_template,request
from pikepdf import Pdf,PdfImage #Pdf → open and read PDF files. PdfImage → extract images from PDF pages
import os


app=Flask(__name__)

upload_folder='uploads'
extracted_folder='extracted'

os.makedirs(upload_folder,exist_ok=True)
os.makedirs(extracted_folder,exist_ok=True)


@app.route("/",methods=['GET','POST'])
def index():
    extracted_files=[] #stores names of extracted images
    error="" #stores error messages to show in HTML
    if request.method=='POST':
        pdf_file=request.files['pdf']
        page=request.form.get('page')

        if pdf_file.filename=="": #if filename is empty
            error="Please upload a pdf"
        elif not page.isdigit():
            error="Page number must be numeric"
        else:
            page=int(page)-1  #converting into 0-based

            pdf_path=os.path.join(upload_folder,pdf_file.filename)
            pdf_file.save(pdf_path) #save uploaded PDF to uploads folder

            pdf=Pdf.open(pdf_path) #Opens the PDF using pikepdf. Allows access to pages and images

            if page<0 or page>=len(pdf.pages):
                error="Invalid page number"
            else:
                p=pdf.pages[page] #Selects the exact page user asked for

                for img_name,raw_img in p.images.items(): #img_name → /Image1, /Image2. raw_img → actual image object
                    pdf_img=PdfImage(raw_img) #Converts raw PDF image into extractable object
                    output_name=f"page{page+1}_{img_name[1:]}" #creates a readable filename
                    pdf_img.extract_to(fileprefix=os.path.join(extracted_folder,output_name)) #Extracts image,Saves as PNG / JPG automatically,Stores inside extracted/ folder
                    extracted_files.append(output_name)
                if not extracted_files:
                    error="No images in this page"

    return render_template('index.html',files=extracted_files,error=error)


if __name__=="__main__":
    app.run(debug=True)