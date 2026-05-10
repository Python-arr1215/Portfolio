from flask import Flask, render_template, request, redirect
import csv

app = Flask(__name__)


@app.route("/")
def my_home():
    return render_template("index.html")

@app.route("/<string:page_name>")
def html_page(page_name):
    return render_template(page_name)

def write_file(data):
    f1 = open('database.txt', 'a')
    name = data['name']
    email = data['email']
    subject = data['subject']
    message = data['message']
    f1.write(f'\n{name}, {email}, {subject}, {message}')

def write_csv(data):
    with open('database.csv', 'a',newline='') as f2:
        name = data['name']
        email = data['email']
        subject = data['subject']
        message = data['message']
        csv_write = csv.writer(f2, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        csv_write.writerow([name, email, subject, message])
@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method == 'POST':
        try:
            data = request.form.to_dict()
            print(data)
            write_csv(data)
            return redirect('thankyou.html')
        except:
            return 'did not save to database'
    else:
        return 'something went wrong.'
