from flask import Flask,render_template,jsonify
import datetime

app=Flask(__name__)


@app.route("/")
def index():
    now=datetime.datetime.now()

    data={
        "hour":now.strftime("%I"),
        "minute":now.strftime("%M"),
        "second":now.strftime("%S"),
        "ampm":now.strftime("%p"),
        "date":now.strftime("%d"),
        "month":now.strftime("%m"),
        "year":now.strftime("%Y"),
        "day":now.strftime("%A")
    }

    return render_template('index.html',time=data)
 

@app.route("/time")  #JavaScript calls this every second
def time_api():
     now = datetime.datetime.now()
     return jsonify({  #Converts Python dictionary → JSON  {"hour":"10","minute":"45","second":"30"}
        "hour": now.strftime("%I"),
        "minute": now.strftime("%M"),
        "second": now.strftime("%S"),
        "ampm": now.strftime("%p"),
        "date": now.strftime("%d"),
        "month": now.strftime("%m"),
        "year": now.strftime("%Y"),
        "day": now.strftime("%A")
    })


if __name__=="__main__":
    app.run(debug=True)
