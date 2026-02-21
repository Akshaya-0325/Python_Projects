from flask import Flask,render_template,request,send_file
import os
import uuid
import qrcode
import qrcode.constants


app=Flask(__name__)

qr_folder="static/qr_codes"
os.makedirs(qr_folder,exist_ok=True)


@app.route("/",methods=["GET","POST"])
def index():
    qr_path=None  #Initially no QR generated
    if request.method=="POST":
        data=request.form.get("data")
        fill=request.form.get("fill_color")
        back=request.form.get("back_color")
        qr=qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_H,border=4,box_size=10)

        qr.add_data(data)  #Encodes user input into QR
        qr.make(fit=True)  #Generates QR pattern

        img=qr.make_image(fill_color=fill,back_color=back) #Converts QR data to image and Applies user-selected colors
        file=f"{uuid.uuid4()}.png"
        qr_path=os.path.join(qr_folder,file)
        img.save(qr_path)
    return render_template("index.html",qr_path=qr_path)   #Sends HTML page and Passes QR image path to frontend


@app.route("/download/<filename>")
def download(filename):
     path=os.path.join(qr_folder,filename)
     return send_file(path,as_attachment=True)


if __name__=="__main__":
    app.run(debug=True)

