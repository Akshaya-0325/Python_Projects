from flask import Flask,render_template,request,send_file
from pikepdf import Pdf
import os

app=Flask(__name__)

upload_folder='uploads'
output_folder='output'

os.makedirs(upload_folder,exist_ok=True)
os.makedirs(output_folder,exist_ok=True)


@app.route("/",methods=['GET','POST'])
def index():
    error=""
    if request.method=='POST':
        files=request.files.getlist('pdfs')

        if not files or files[0].filename=="":  # if no file selected or empty filename
            error='please upload at least one pdf'
        else:
            new_pdf=Pdf.new()  # create an empty PDF which will contain merged pages

            for file in files:
                pdf_path=os.path.join(upload_folder,file.filename)
                file.save(pdf_path)

                old_pdf=Pdf.open(pdf_path)  #Opens uploaded PDF using pikepdf
                new_pdf.pages.extend(old_pdf.pages) #Adds all pages of uploaded PDF into new_pdf
            
            output_path=os.path.join(output_folder,'merged.pdf') #Path where merged PDF will be saved
            new_pdf.save(output_path)
            
            return send_file(output_path,as_attachment=True) #Sends merged PDF to browser. as_attachment=True forces download
    return render_template('index.html',error=error)


if __name__=='__main__':
    app.run(debug=True)