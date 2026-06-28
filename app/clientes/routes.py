from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.extensions import db
from app.clientes import clientes_bp
from app.clientes.models import Cliente

@clientes_bp.route("/")
@login_required
def index():
    clientes = Cliente.query.all()
    return render_template("clientes/index.html", clientes=clientes)

@clientes_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        nombre = request.form["nombre"]
        nit_ci = request.form["nit_ci"]
        telefono = request.form["telefono"]

        if Cliente.query.filter_by(nit_ci=nit_ci).first():
            flash("La cédula o NIT ingresado ya existe", "warning")
            return redirect(url_for("clientes.create"))

        nuevo_c = Cliente(nombre=nombre, nit_ci=nit_ci, telefono=telefono)
        db.session.add(nuevo_c)
        db.session.commit()
        return redirect(url_for("clientes.index"))
    return render_template("clientes/create.html")

# NUEVA RUTA AGREGADA PARA EDITAR
@clientes_bp.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit(id):
    cliente = Cliente.query.get_or_404(id)
    if request.method == "POST":
        cliente.nombre = request.form["nombre"]
        cliente.nit_ci = request.form["nit_ci"]
        cliente.telefono = request.form["telefono"]
        
        db.session.commit()
        return redirect(url_for("clientes.index"))
    return render_template("clientes/edit.html", cliente=cliente)