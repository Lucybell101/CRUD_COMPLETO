from flask import Flask ,render_template, request , redirect, url_for
import os
import database as db 
template_dir = os.path.dirname(os.path.abspath(os.path.dirname(__file__)))
# ...código existente...
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'templates')
# ...código existente...

app = Flask(__name__, template_folder=template_dir)


#ruttas

@app.route('/')
def home():
    cursor = db.database.cursor()
    cursor.execute('SELECT * FROM usuarios')
    myresult =cursor.fetchall()
    #covertir los datos a diccionario
    insertObject =[]
    columnNames = [column[0] for column in cursor.description]
    for record in myresult:
        insertObject.append(dict(zip(columnNames,record)))
    cursor.close()

    return render_template('crud.html',  data=insertObject)

#ruta de guuardar usuarios en bd
@app.route('/user' , methods=['POST'])
def addUser():
    
    nombres=request.form['nombres']
    apellidos=request.form['apellidos']
    cedula=request.form['cedula']
    direccion=request.form['direccion']
    telefono=request.form['telefono']
    correo=request.form['correo']
    password=request.form['password']
    if  nombres and apellidos and cedula and direccion and telefono and correo and password:
        cursor =db.database.cursor()
        sql = "INSERT INTO usuarios (nombres, apellidos, cedula, direccion, telefono, correo, password) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        data = (nombres, apellidos, cedula, direccion, telefono, correo, password)
        cursor.execute(sql, data)
        db.database.commit()
        return redirect(url_for('home'))
    
@app.route('/delete/<string:id_usuario>')
def delete(id_usuario):
    cursor =db.database.cursor()
    sql = "DELETE FROM usuarios WHERE id_usuario=%s)"
    data = (id_usuario,)

    cursor.execute('DELETE FROM usuarios WHERE id_usuario = %s', (id_usuario,))
    db.database.commit()
    return redirect(url_for('home'))

# ...existing code...
@app.route('/edit/<string:id_usuario>', methods=['POST'])
def edit(id_usuario):
    nombres=request.form['nombres']
    apellidos=request.form['apellidos']
    cedula=request.form['cedula']
    direccion=request.form['direccion']
    telefono=request.form['telefono']
    correo=request.form['correo']
    password=request.form['password']
    if  nombres and apellidos and cedula and direccion and telefono and correo and password:
        cursor =db.database.cursor()
        sql = "UPDATE usuarios SET nombres=%s, apellidos=%s, cedula=%s, direccion=%s, telefono=%s, correo=%s, password=%s WHERE id_usuario=%s"
        data = (nombres, apellidos, cedula, direccion, telefono, correo, password, id_usuario)
        cursor.execute(sql, data)
        db.database.commit()
        return redirect(url_for('home'))
    return redirect(url_for('home'))
# ...existing code...


if __name__ ==  '__main__':
    app.run(debug=True, port=4000) # Change port as needed