from flask import Fask
app=Fask(__name__)

@app.route('/')
def home():
    return "hello world"

if __name__=='main':
    app.run(debug=True)