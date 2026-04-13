from flask import Flask , render_template , request , session , redirect , url_for , flash

app = Flask(__name__)
app.secret_key= 'clave_secreta_flask'

USUARIO_VALIDO = [
    {"email":"jefe@automotora.cl" , "password":"boss"},
    {"email":"empleado@automotora.cl" , "password":"worker"},
    {"email":"cliente@automotora.cl" , "password":"client"}
]

AUTOS = [
    {"id":1 , "Nombre":"Tesla" , "Precio":27000000 , "img":"tesla.jpg"} ,
    {"id":2 , "Nombre":"BMW" , "Precio":35000000 , "img":"BMW.jpg"} ,
    {"id":3 , "Nombre":"Peugeot" , "Precio":14600000, "img":"peugeot.jpg"} ,
    {"id":4 , "Nombre":"Mitsubichi" , "Precio":15800000 , "img":"mitsubichi.jpg"}
]

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/auth', methods=['POST'])
def auth():
    email = request.form.get('email')
    password = request.form.get('password')

    for user in USUARIO_VALIDO:
        if email == user['email'] and password == user['password']:
            session['user'] = email
            return redirect(url_for('index'))
    flash('Correo o contraseña incorrecta, intente de nuevo','danger')
    return redirect(url_for('login'))
    
@app.route('/index')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', autos=AUTOS)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))




if __name__ == '__main__':
    app.run(debug=True)
