from flask import Flask , render_template


# colour palette api- https://colormagic.app/api
# object api- https://docs.iotools.cloud/api-reference/generators/random-object-generator
app = Flask(__name__)

@app.route('/' , methods=['GET', 'POST'])
def home_page():
    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True, port=5000)