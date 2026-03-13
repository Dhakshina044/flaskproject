from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:4321@localhost/shop'

db = SQLAlchemy(app)

class Service(db.Model):
    __tablename__="services"
    id = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(100))
    subtitle = db.Column(db.String(150))
    description = db.Column(db.Text)
    price = db.Column(db.Integer)
    image_url = db.Column(db.String(200))
    status = db.Column(db.Boolean,default=True)
    delete_status = db.Column(db.Boolean,default=False)
    category_id = db.Column(db.Integer)
    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    updated_at = db.Column(db.DateTime,onupdate=datetime.utcnow)

    def to_dict(self):

        return{
            "id":self.id,
            "title":self.title,
            "subtitle":self.subtitle,
            "description":self.description,
            "price":self.price,
            "image_url":self.image_url,
            "status":self.status,
            "category_id":self.category_id,
            "created_at":self.created_at
        }

with app.app_context():
    db.create_all()

@app.route("/services",methods=["POST"])
def create_service():

    data=request.json

    service=Service(
        title=data["title"],
        subtitle=data["subtitle"],
        description=data["description"],
        price=data["price"],
        image_url=data["image_url"],
        category_id=data["category_id"]
    )

    db.session.add(service)
    db.session.commit()

    return jsonify({"message":"service created"})

@app.route("/services",methods=["GET"])
def get_services():

    services=Service.query.filter_by(delete_status=False).all()

    return jsonify([s.to_dict() for s in services])

@app.route("/services/<int:id>",methods=["GET"])
def get_service(id):

    service=Service.query.get(id)

    if service:
        return jsonify(service.to_dict())
    else:
        return jsonify({"message":"service not found"})


@app.route("/services/category/<int:cid>",methods=["GET"])
def service_by_category(cid):

    services=Service.query.filter_by(category_id=cid).all()

    return jsonify([s.to_dict() for s in services])


@app.route("/services/<int:id>",methods=["PUT"])
def update_service(id):

    service=Service.query.get(id)

    data=request.json

    service.title=data["title"]
    service.subtitle=data["subtitle"]
    service.description=data["description"]
    service.price=data["price"]

    db.session.commit()

    return jsonify({"message":"service updated"})


if __name__=="__main__":
    app.run(debug=True)