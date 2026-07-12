from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
   return jsonify({"message": "Hello World!"
                   })
@app.route("/about")
def about():
    return jsonify({"name": "Sreeja",
                    "track":"Backend Engineering",
                    "college":"Haldia Institute of Technology and Management",
                    })
if __name__ == "__main__":
    app.run(debug=True)