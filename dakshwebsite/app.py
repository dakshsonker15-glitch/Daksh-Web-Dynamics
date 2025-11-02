from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')



@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    name = request.form.get('name')
    message = request.form.get('message')
    return f"Thank you {name}! We received your message: {message}"

if __name__ == "__main__":
    app.run(debug=True)
