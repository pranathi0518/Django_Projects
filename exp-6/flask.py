from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello():
    return "23b01a12f3!!!!!!"
if __name__ == 'main':
    app.run(debug=True)