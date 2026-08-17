from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,email,password,phone,country_id) values (:username,:email,:password,:phone,:country_id)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','email','password','phone','country_id']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','email','password','phone','country_id']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','email','password','phone','country_id']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        tousleslanguage= query_db("select * from language")

        one_user = query_db("insert into country (name,language_id) values (:name,:language_id)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country", tousleslanguage=tousleslanguage)


    tousleslanguage= query_db("select * from language")

    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country", tousleslanguage=tousleslanguage)

@app.route("/add_one_language", methods=["GET","POST"])
def add_one_language():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into language (name,short_name) values (:name,:short_name)",hey)
        user = query_db('select * from language')

        return render_template("languageform.html", languages=user, one_user=one_user, the_title="add new language")


    user = query_db('select * from language')
    one_user = query_db("select * from language limit 1", one=True)
    return render_template("languageform.html", languages=user, one_user=one_user, the_title="add new language")

@app.route("/add_one_carte_visuelle", methods=["GET","POST"])
def add_one_carte_visuelle():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)

        uploaded_file = request.files['pic']
        if uploaded_file.filename != '':
            uploaded_file.save(os.path.join('static/photos', uploaded_file.filename))

        hey["pic"]=uploaded_file.filename


        touslesuser= query_db("select * from user")

        tousleslanguage= query_db("select * from language")

        one_user = query_db("insert into carte_visuelle (pic,user_id,description,timestamp,language_id,lat,lon,place_name) values (:pic,:user_id,:description,:timestamp,:language_id,:lat,:lon,:place_name)",hey)
        user = query_db('select * from carte_visuelle')

        return render_template("carte_visuelleform.html", carte_visuelles=user, one_user=one_user, the_title="add new carte_visuelle", touslesuser=touslesuser, tousleslanguage=tousleslanguage)


    touslesuser= query_db("select * from user")

    tousleslanguage= query_db("select * from language")

    user = query_db('select * from carte_visuelle')
    one_user = query_db("select * from carte_visuelle limit 1", one=True)
    return render_template("carte_visuelleform.html", carte_visuelles=user, one_user=one_user, the_title="add new carte_visuelle", touslesuser=touslesuser, tousleslanguage=tousleslanguage)

@app.route("/add_one_post", methods=["GET","POST"])
def add_one_post():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        tousleslanguage= query_db("select * from language")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into post (language_id,content,user_id,lat,lon,place_name) values (:language_id,:content,:user_id,:lat,:lon,:place_name)",hey)
        user = query_db('select * from post')

        return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post", tousleslanguage=tousleslanguage, touslesuser=touslesuser)


    tousleslanguage= query_db("select * from language")

    touslesuser= query_db("select * from user")

    user = query_db('select * from post')
    one_user = query_db("select * from post limit 1", one=True)
    return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post", tousleslanguage=tousleslanguage, touslesuser=touslesuser)

@app.route("/add_one_translation_for_visitor", methods=["GET","POST"])
def add_one_translation_for_visitor():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescarte= query_db("select * from carte")

        touslescountry= query_db("select * from country")

        tousleslanguage= query_db("select * from language")

        one_user = query_db("insert into translation_for_visitor (carte_id,country_id,language_id) values (:carte_id,:country_id,:language_id)",hey)
        user = query_db('select * from translation_for_visitor')

        return render_template("translation_for_visitorform.html", translation_for_visitors=user, one_user=one_user, the_title="add new translation_for_visitor", touslescarte=touslescarte, touslescountry=touslescountry, tousleslanguage=tousleslanguage)


    touslescarte= query_db("select * from carte")

    touslescountry= query_db("select * from country")

    tousleslanguage= query_db("select * from language")

    user = query_db('select * from translation_for_visitor')
    one_user = query_db("select * from translation_for_visitor limit 1", one=True)
    return render_template("translation_for_visitorform.html", translation_for_visitors=user, one_user=one_user, the_title="add new translation_for_visitor", touslescarte=touslescarte, touslescountry=touslescountry, tousleslanguage=tousleslanguage)

