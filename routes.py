from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
from sqlalchemy.orm import  Session
from database import engine, Base
from models import Greetings
from fake import fake
from flask_paginate import Pagination
from app import app
import math



@app.route("/dummydata/", methods=["GET","POST"])
def dummydata():
        with Session(engine) as session:
            for i in range(1000):
                g=Greetings(name=fake.name(), welcome=fake.welcome(),compliment=fake.compliment())
                session.add(g)
            session.commit()
        return render_template("home.html")



@app.route("/", methods=["GET", "POST"])
def userdata():
    if request.method == "POST":
        print("===============>> ", request.form)
        name = request.form.get("name")
        welcome = request.form.get("welcome")
        compliment = request.form.get("compliment")
        with Session(engine) as session:
            g = Greetings(name=name, welcome=welcome, compliment=compliment)

            session.add(g)
            session.commit()

            print("========DONE=====")

            return render_template("home.html")
    return render_template("home.html")


fetchedrows=[]
@app.route("/data/", methods=["GET", "POST"])
def data():
    rownumm = request.form["rownumber"]
    if not rownumm:
        return render_template("index.html")
    rownum = int(rownumm)
    with Session(engine) as session:
        

        columns = columns = [col.capitalize() for col in Greetings.__table__.columns.keys()]

        res = session.query(Greetings).limit(1).offset(rownum - 1).first()
        

        if res:
            fetchedrows.append(res)

        for row in fetchedrows:
            print(row.id, row.name)
        
        print(fetchedrows)

        return render_template("home.html", columns=columns, results=fetchedrows)
    return render_template("home.html")



PAGE_SIZE = 5

@app.route("/wholetable/")
def whole_table():
    page = request.args.get("page", 1, type=int)
    page = max(page, 1)

    with Session(engine) as session:
        total = session.query(Greetings).count()

        total_pages = max(1, math.ceil(total / PAGE_SIZE))

        # Prevent going beyond the last page
        if page > total_pages:
            page = total_pages

        results = (
            session.query(Greetings)
            .offset((page - 1) * PAGE_SIZE)
            .limit(PAGE_SIZE)
            .all()
        )
        

        columns = columns = [col.capitalize() for col in Greetings.__table__.columns.keys()]

    # Build page list: 1 ... 4 5 6 ... 20
    pages = []

    if total_pages <= 7:
        pages = list(range(1, total_pages + 1))
    else:
        pages.append(1)

        if page > 3:
            pages.append("...")

        start = max(2, page - 1)
        end = min(total_pages - 1, page + 1)

        pages.extend(range(start, end + 1))

        if page < total_pages - 2:
            pages.append("...")

        pages.append(total_pages)

    return render_template(
        "table.html",
        columns=columns,
        results=results,
        page=page,
        total_pages=total_pages,
        pages=pages,
    )


@app.route('/delete/<id>', methods=["GET","POST"])
def delete(id):
    with Session(engine) as session:
        row=session.query(Greetings).filter_by(id=id).first()
        session.delete(row)
        session.commit()
    return redirect(url_for('whole_table'))



@app.route('/update/<int:id>', methods=["GET","POST"])
def update(id):
    with Session(engine) as session:

        if request.method == "POST":
            name=request.form.get("name")
            welcome=request.form.get("welcome")
            compliment=request.form.get("compliment")
            session.query(Greetings).filter(Greetings.id==id).update({
                        "name":name,
                        "welcome":welcome,
                        "compliment":compliment
                    })
            session.commit()
            return redirect(url_for('whole_table'))
        row = session.query(Greetings).filter_by(id=id).first()
        
    return render_template("update.html", row=row, id=id)
    


   


@app.route("/deletetable/", methods=["GET","POST"])
def deletetable():
    Greetings.__table__.drop(engine)
    Base.metadata.create_all(engine)
    return redirect(url_for("userdata"))
    
            


    
        

