import cohere
from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # CSRF protection

# Define the form
class Form(FlaskForm):
    text = StringField('Enter your message', validators=[DataRequired()])
    submit = SubmitField('Submit')

# Home route
@app.route('/', methods=['GET', 'POST'])
def home():
    form = Form()
    co = cohere.Client('6N7kAFe2MgJU9iPTKPafmLwK7zovAelWGDU4IZ25')  # Use your real API key

    output = None
    if form.validate_on_submit():
        text = form.text.data

        # Use Cohere's chat API instead of generate
        response = co.chat(message=text)
        output = response.text

    return render_template('home.html', form=form, output=output)

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)
