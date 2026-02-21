from flask import Flask,render_template,request
from pdf2image import convert_from_path
import os

app=Flask(__name__)


upload_folder='uploads'
output_folder='output'

os.makedirs(upload_folder,exist_ok=True)
os.makedirs(output_folder,exist_ok=True)


@app.route("/",methods=['GET','POST'])
def index():
    message=""
    if request.method=='POST':
        if 'pdf' not in request.files:
            message="No file selected"
            return render_template('index.html',message=message)
        pdf_file=request.files['pdf'] #Retrieves the uploaded PDF file object
        if pdf_file.filename=="": #Checks if user selected a file but didn’t choose one
            message='No file selected'
            return render_template('index.html',message=message)
        pdf_path=os.path.join(upload_folder,pdf_file.filename)
        pdf_file.save(pdf_path)

        images=convert_from_path(pdf_path)

        for i,img in enumerate(images):
            img.save(f'{output_folder}/page_{i+1}.png','PNG')
        
        message=f'Converted {len(images)} pages succesfully'

    return render_template('index.html',message=message)

if __name__=='__main__':
    app.run(debug=True)

