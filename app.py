from flask import Flask,render_template,request

app=Flask(__name__)

@app.route("/uploads",methods=["GET","POST"])
def upload_file():
    if request.method=="POST":
        f=request.files["the_file"]
        f.save("./uploads")

@app.route("/")
def home():
    return render_template("index.html")

if __name__=="__main__":
    app.run(debug=True)