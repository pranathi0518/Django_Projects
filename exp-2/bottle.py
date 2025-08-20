from bottle import Bottle,run
app=Bottle()
@app.route("/")
def hello():
    return "Hollaaaaaaaaa Userrrrrrr!!!!!!"
if __name__ == "main":
    run(app,host='localhost',port=5000)