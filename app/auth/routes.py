from flask import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from app.extensions import db, bcrypt
from app.auth import auth_bp
from app.auth.models import Usuario, Rol

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        rol_nombre = request.form.get("rol", "Vendedor")

        user_exists = Usuario.query.filter_by(username=username).first() 
        if user_exists:
            flash("El nombre de usuario ya existe.", "danger") 
            return redirect(url_for("auth.register"))

        rol = Rol.query.filter_by(nombre=rol_nombre).first()
        if not rol:
            rol = Rol(nombre=rol_nombre)
            db.session.add(rol)
            db.session.commit()

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8") 
        nuevo_usuario = Usuario(username=username, password=hashed_password, rol_id=rol.id)
        
        db.session.add(nuevo_usuario)
        db.session.commit()
        flash("Usuario registrado correctamente", "success") 
        return redirect(url_for("auth.login")) 
    return render_template("auth/register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = Usuario.query.filter_by(username=username).first() 
        if user and bcrypt.check_password_hash(user.password, password): 
            login_user(user) 
            flash("Usuario loggeado con éxito", "success") 
            return redirect(url_for("core.dashboard"))
        
        flash("Usuario o contraseña incorrectos", "danger") 
    return render_template("auth/login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user() 
    return redirect(url_for('auth.login'))

@auth_bp.route("/usuarios")
@login_required
def usuarios_index():
    # Consultamos todos los usuarios registrados en el sistema
    usuarios = Usuario.query.all()
    return render_template("auth/usuarios_index.html", usuarios=usuarios)