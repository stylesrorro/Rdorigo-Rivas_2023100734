from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


lotes = [
    {
        "tipo": "Ternero",
        "descripcion": "Bovino joven, generalmente al pie de la madre.",
        "cantidad": 10,
        "precio": 5000000,
        "imagen": "https://www.google.com/imgres?q=ternero&imgurl=https%3A%2F%2Fa.storyblok.com%2Ff%2F160385%2F81ee60ce87%2Fcuidados_antes_despues_nacimiento_ternero.jpg&imgrefurl=https%3A%2F%2Fwww.contextoganadero.com%2Fganaderia-sostenible%2Fque-hacer-antes-y-durante-el-nacimiento-del-ternero&docid=JSE0tiJ4IKISTM&tbnid=7SZ47y5zyk9w9M&vet=12ahUKEwifl7-T_J-RAxWtJrkGHRgIG3gQM3oECBwQAA..i&w=500&h=340&hcb=2&ved=2ahUKEwifl7-T_J-RAxWtJrkGHRgIG3gQM3oECBwQAA"
    },
    {
        "tipo": "Novillito",
        "descripcion": "Macho castrado de destete hasta aprox 2 años.",
        "cantidad": 5,
        "precio": 6000000,
        "imagen": "https://news.agrofystatic.com/novillito_fyo_precio_record_0.jpg?d=620x375"
    },
    {
        "tipo": "Novillo",
        "descripcion": "Macho castrado de más de dos años.",
        "cantidad": 3,
        "precio": 7000000,
        "imagen": "https://ganaderos.cr/wp-content/uploads/2024/04/20231012_091940-1024x768.jpg"
    },
    {
        "tipo": "Vaquillona",
        "descripcion": "Hembra desde el destete hasta su primera parición.",
        "cantidad": 7,
        "precio": 9000000,
        "imagen": "https://www.nutriar.com/wp-content/uploads/2022/04/vaquillonas.jpg"
    },
    {
        "tipo": "Vaca",
        "descripcion": "Hembra adulta.",
        "cantidad": 4,
        "precio": 12000000,
        "imagen": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ2MzTSLBm9805rA-3x0F0lLRnJ8GwYCXzz-g&s"
    },
    {
        "tipo": "Toro",
        "descripcion": "Macho no castrado.",
        "cantidad": 2,
        "precio": 15000000,
        "imagen": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Sanchez_Cobaleda.jpg"
    }
]

@app.route('/')
def index():
    return render_template('index.html', lotes=lotes)

@app.route('/contact', methods=['POST'])
def contact():
    nombre = request.form['nombre']
    correo = request.form['correo']
    celular = request.form['celular']
    horario = request.form['horario']
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)