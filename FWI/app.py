from flask import Flask,request,render_template,jsonify,url_for
import numpy as np
import pandas as pd
import pickle
from sklearn.preprocessing import StandardScaler


application=Flask(__name__)
app=application


ridge_model=pickle.load(open('models/ridge.pkl','rb'))
scaler=pickle.load(open('models/scaler.pkl','rb'))



@app.route("/")
def index():
    return render_template('index.html')


@app.route("/predictdata",methods=['GET','POST'])
def predict_data():
    if request.method=='POST':
        Temperature=float(request.form.get('Temperature'))
        RH=float(request.form.get('RH'))
        Ws=float(request.form.get('Ws'))
        Rain=float(request.form.get('Rain'))
        FFMC=float(request.form.get('FFMC'))
        DMC=float(request.form.get('DMC'))
        ISI=float(request.form.get('ISI'))
        Classes=float(request.form.get('Classes'))
        Region=float(request.form.get('Region'))

        new_data=scaler.transform([[Temperature,RH,Ws,Rain,FFMC,DMC,ISI,Classes,Region]])
        res=ridge_model.predict(new_data)

        return render_template('home.html',results=res[0])
    else:
        return render_template("home.html")


if __name__=="__main__":
    app.run(host='0.0.0.0',debug=True)