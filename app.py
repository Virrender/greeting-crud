from database import engine, Base
from flask import Flask
app = Flask(__name__)
import models
Base.metadata.create_all(engine)
from routes import app




if __name__ == "__main__":
    app.run(debug=True)
