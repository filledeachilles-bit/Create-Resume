from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Your resume information goes here
    my_resume = {
        "name": "Jane Doe",
        "title": "Software Engineering Student",
        "email": "jane.doe@example.com",
        "about": "Passionate about building clean web apps with Python.",
        "skills": ["Python", "Flask", "HTML", "CSS", "SQL"],
        "education": "BS in Computer Science - Expected 2027"
    }
    return render_template('resume.html', user=my_resume)

if __name__ == '__main__':
    app.run(debug=True)
