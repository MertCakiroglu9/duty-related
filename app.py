from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for
)

from flask_sqlalchemy import SQLAlchemy

from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from config import Config



app = Flask(__name__)

app.config.from_object(Config)



db = SQLAlchemy(app)



login_manager = LoginManager()

login_manager.login_view = "login"

login_manager.init_app(app)




# -----------------
# VERİTABANI
# -----------------


class User(
    db.Model,
    UserMixin
):

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )


    password = db.Column(
        db.String(200),
        nullable=False
    )




class Gorev(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    ad = db.Column(
        db.String(200),
        nullable=False
    )


    kategori = db.Column(
        db.String(50)
    )


    oncelik = db.Column(
        db.String(20)
    )


    tarih = db.Column(
        db.String(20)
    )


    tamamlandi = db.Column(
        db.Boolean,
        default=False
    )


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )




@login_manager.user_loader
def load_user(user_id):

    return User.query.get(
        int(user_id)
    )





with app.app_context():

    db.create_all()





# -----------------
# KULLANICI
# -----------------


@app.route("/register", methods=["GET","POST"])
def register():


    if request.method == "POST":


        username = request.form["username"]

        password = request.form["password"]



        yeni = User(

            username=username,

            password=
            generate_password_hash(password)

        )


        db.session.add(yeni)

        db.session.commit()



        return redirect("/login")



    return render_template(
        "register.html"
    )






@app.route("/login", methods=["GET","POST"])
def login():


    if request.method == "POST":


        user = User.query.filter_by(

            username=request.form["username"]

        ).first()



        if user and check_password_hash(

            user.password,

            request.form["password"]

        ):

            login_user(user)

            return redirect("/")



    return render_template(
        "login.html"
    )






@app.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect("/login")







# -----------------
# ANA SAYFA
# -----------------


@app.route("/")
@login_required
def index():


    gorevler = Gorev.query.filter_by(

        user_id=current_user.id

    ).all()



    return render_template(

        "index.html",

        gorevler=gorevler

    )





@app.route("/ekle", methods=["POST"])
@login_required
def ekle():


    gorev = Gorev(

        ad=request.form["gorev"],

        kategori=request.form["kategori"],

        oncelik=request.form["oncelik"],

        tarih=request.form["tarih"],

        user_id=current_user.id

    )


    db.session.add(gorev)

    db.session.commit()


    return redirect("/")





@app.route("/sil/<int:id>")
@login_required
def sil(id):


    gorev = Gorev.query.get_or_404(id)


    if gorev.user_id == current_user.id:

        db.session.delete(gorev)

        db.session.commit()



    return redirect("/")






@app.route("/tamamla/<int:id>")
@login_required
def tamamla(id):


    gorev = Gorev.query.get_or_404(id)


    if gorev.user_id == current_user.id:

        gorev.tamamlandi = not gorev.tamamlandi

        db.session.commit()



    return redirect("/")







if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
