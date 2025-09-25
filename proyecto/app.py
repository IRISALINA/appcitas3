from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'secreto'


def recomendar_lugares(lugar, presupuesto):
    sugerencias = []

    # Perfil económico (<= 500)
    if presupuesto == "economico":
        if lugar == "restaurante":
            sugerencias = [
                ("Taquería La Choza", "$200 – $400"),
                ("Lonches El Pesebre", "$150 – $300"),
                ("Tacos Providencia", "$250 – $400"),
                ("Birriería las 9 Esquinas", "$200 – $350"),
                ("Tortas Ahogadas El Guerito", "$150 – $250")
            ]
        elif lugar == "comida rapida":
            sugerencias = [
                ("Burguer Station GDL", "$150 – $250"),
                ("Wings Army Chapultepec", "$200 – $350"),
                ("Pizza del Perro Negro", "$200 – $400"),
                ("McCarthy's Irish Pub (botanas)", "$200 – $400"),
                ("Little Caesars", "$100 – $200")
            ]
        elif lugar == "cafeteria":
            sugerencias = [
                ("PalReal Café", "$200 – $400"),
                ("Café Impronta", "$150 – $300"),
                ("El Terrible Juan Café", "$200 – $350"),
                ("Café Benito / Sala Juárez", "$200 – $400"),
                ("Fitzroy Espresso Bar", "$150 – $250")
            ]
        elif lugar == "museo":
            sugerencias = [
                ("Museo de las Artes UDG", "entrada gratuita"),
                ("Museo Cabañas", "$80"),
                ("Museo Trompo Mágico", "$60"),
                ("Museo del Periodismo", "$30"),
                ("Ex Convento del Carmen (galería)", "gratis / bajo costo")
            ]
        elif lugar == "karaoke":
            sugerencias = [
                ("Karaoke Bar Tokio", "$300 – $500"),
                ("Karaoke Garden Chapultepec", "$200 – $400"),
                ("King's Karaoke", "$200 – $500"),
                ("Rockabilly Karaoke Bar", "$250 – $400"),
                ("Sing Karaoke", "$200 – $350")
            ]
        elif lugar == "pintar":
            sugerencias = [
                ("Parque Metropolitano", "gratis o picnic $100 – $200"),
                ("Bosque Los Colomos", "entrada $20"),
                ("Parque Revolución", "gratis"),
                ("Parque Alcalde", "gratis"),
                ("Parque Agua Azul", "$20")
            ]
        elif lugar == "musica":
            sugerencias = [
                ("Foro Independencia", "$200 – $400"),
                ("C3 Stage", "$250 – $500"),
                ("Palíndromo (bar cultural)", "$200 – $400"),
                ("Cantina La Fuente (música tradicional)", "$200 – $350"),
                ("Centro Cultural Bretón", "$150 – $300")
            ]

    # Perfil intermedio (600–900)
    elif presupuesto == "intermedio":
        if lugar == "restaurante":
            sugerencias = [
                ("La Tequila", "$600 – $900"),
                ("Santo Coyote", "$600 – $850"),
                ("La Matera", "$700 – $900"),
                ("La Vaca Argentina", "$650 – $900"),
                ("La Docena Oyster Bar", "$700 – $900")
            ]
        elif lugar == "comida rapida":
            sugerencias = [
                ("VIPS Andares", "$400 – $600"),
                ("California Wraps Premium", "$350 – $550"),
                ("Fogón de Jesús", "$450 – $650"),
                ("El Tío Lucas", "$500 – $700"),
                ("P.F. Chang's", "$600 – $800")
            ]
        elif lugar == "cafeteria":
            sugerencias = [
                ("Café Benito", "$300 – $600"),
                ("PalReal (platillos completos)", "$400 – $700"),
                ("Café Providencia", "$300 – $600"),
                ("Américas 2455 Café", "$350 – $650"),
                ("Palomar de los González (café + vista)", "$400 – $700")
            ]
        elif lugar == "museo":
            sugerencias = [
                ("Museo Cabañas (tour guiado)", "$150 – $200"),
                ("Museo Trompo Mágico (experiencias)", "$100 – $200"),
                ("Museo de la Ciudad (eventos especiales)", "$120 – $250"),
                ("Museo del Premio Nacional de la Cerámica", "$80 – $150"),
                ("Casa ITESO Clavigero", "$100 – $180")
            ]
        elif lugar == "karaoke":
            sugerencias = [
                ("Karaoke Bar VIP", "$400 – $600"),
                ("Karaoke Lounge Andares", "$500 – $700"),
                ("Sing Sing Karaoke Bar", "$450 – $650"),
                ("Music Room Karaoke", "$400 – $600"),
                ("Voice Club Karaoke", "$500 – $700")
            ]
        elif lugar == "pintar":
            sugerencias = [
                ("Taller de pintura en Chapultepec", "$300 – $500"),
                ("Clases de arte en Centro Cultural", "$350 – $550"),
                ("Workshop en Casa ITESO", "$400 – $600"),
                ("Sesión de pintura en Parque Metropolitano", "$200 – $400"),
                ("Taller creativo en López Cotilla", "$300 – $500")
            ]
        elif lugar == "musica":
            sugerencias = [
                ("Teatro Diana", "$600 – $900"),
                ("Concierto en PALCCO", "$700 – $900"),
                ("Foro C3 Rooftop", "$500 – $800"),
                ("Eventos de jazz en Café Bretón", "$600 – $900"),
                ("Conciertos en Teatro Galerías", "$600 – $900")
            ]

    # Perfil lujoso (> 1000)
    else:
        if lugar == "restaurante":
            sugerencias = [
                ("Pujol GDL (nuevo concepto)", "$1500+"),
                ("Restaurante Alcalde (estrella Michelin)", "$1200 – $1800"),
                ("Restaurante Magno Brasserie", "$1000 – $1400"),
                ("Hueso (alta cocina de autor)", "$1000 – $1600"),
                ("La Docena (premium)", "$1000 – $1400")
            ]
        elif lugar == "comida rapida":
            sugerencias = [
                ("Harry's Prime Steakhouse & Raw Bar", "$1200 – $2000"),
                ("Ruth's Chris Steak House", "$1000 – $1800"),
                ("Morton's The Steakhouse", "$1500 – $2500"),
                ("Fogo de Chão", "$800 – $1500"),
                ("The Capital Grille", "$1200 – $2000")
            ]
        elif lugar == "cafeteria":
            sugerencias = [
                ("Café de Autor en Hotel Demetria", "$600 – $1000"),
                ("Experiencia de café en Rooftop Andares", "$700 – $1200"),
                ("Café Premium en Hotel Hyatt", "$500 – $900"),
                ("Té y café en Four Seasons", "$800 – $1500"),
                ("Cafetería exclusiva en Galerías", "$400 – $800")
            ]
        elif lugar == "museo":
            sugerencias = [
                ("Exposición exclusiva Hospicio Cabañas", "$1000+ con cena"),
                ("Experiencia privada Museo Trompo Mágico", "$1200+"),
                ("Eventos de gala en Museo de las Artes", "$1000 – $1800"),
                ("Tour privado de galerías de arte en Americana", "$1200 – $1600"),
                ("Exposición en galería Kurimanzutto", "$1000+")
            ]
        elif lugar == "karaoke":
            sugerencias = [
                ("Sala VIP privada en Karaoke Premium", "$1000 – $1500"),
                ("Karaoke Suite en Hotel Riu", "$1200 – $1800"),
                ("Experiencia exclusiva en Voice Club", "$800 – $1200"),
                ("Sala privada en Karaoke Diamante", "$1000 – $1600"),
                ("Evento personalizado en Sing Luxury", "$1500+")
            ]
        elif lugar == "pintar":
            sugerencias = [
                ("Taller privado con artista local", "$1000 – $1500"),
                ("Sesión de pintura en estudio exclusivo", "$800 – $1200"),
                ("Workshop premium en centro cultural", "$600 – $1000"),
                ("Experiencia de arte en galería privada", "$1200 – $1800"),
                ("Clase magistral de pintura", "$1000 – $1600")
            ]
        elif lugar == "musica":
            sugerencias = [
                ("Concierto Auditorio Telmex (VIP)", "$1200 – $2000"),
                ("Concierto Teatro Degollado (gala)", "$1000 – $1800"),
                ("Eventos exclusivos PALCCO", "$1200 – $2000"),
                ("Cena + jazz en Cantina La 20 VIP", "$1000 – $1600"),
                ("Experiencia privada en rooftop de Andares", "$1500+")
            ]

    return sugerencias

@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/formulario')
def formulario():
    session.clear()
    return render_template('formulario.html')

# PASO 1: Horario
@app.route('/paso1', methods=['GET', 'POST'])
def paso1():
    if request.method == 'POST':
        session['hora'] = request.form['hora']
        return redirect(url_for('paso2'))
    
    return render_template('paso1.html')

# PASO 2: Tipo de plan
@app.route('/paso2', methods=['GET', 'POST'])
def paso2():
    if request.method == 'POST':
        session['plan'] = request.form['plan']
        return redirect(url_for('paso3'))
    
    return render_template('paso2.html')

# PASO 3: Lugar específico
@app.route('/paso3', methods=['GET', 'POST'])
def paso3():
    if request.method == 'POST':
        if session.get('plan') == 'comer':
            session['lugar'] = request.form['lugar_comer']
        else:
            session['lugar'] = request.form['lugar_actividad']
        return redirect(url_for('paso4'))
    
    plan = session.get('plan', '')
    return render_template('paso3.html', plan=plan)

# PASO 4: Presupuesto
@app.route('/paso4', methods=['GET', 'POST'])
def paso4():
    if request.method == 'POST':
        session['presupuesto'] = request.form['presupuesto']
        return redirect(url_for('resultados'))
    
    return render_template('paso4.html')

# RESULTADOS FINALES
@app.route('/resultados')
def resultados():
    try:
        # Obtener datos de la sesión
        hora = session.get('hora', '')
        plan = session.get('plan', '')
        lugar = session.get('lugar', '')
        presupuesto = session.get('presupuesto', '')
        
        # Obtener recomendaciones
        sugerencias = recomendar_lugares(lugar, presupuesto)
        
        return render_template('resultados.html', 
                             sugerencias=sugerencias,
                             lugar=lugar,
                             presupuesto=presupuesto,
                             hora=hora,
                             plan=plan)
    
    except Exception as e:
        print(f"Error: {e}")
        return "Error al procesar la solicitud. Por favor intenta nuevamente."

# ... (mantén el resto del código igual) ...


@app.route('/recomendar', methods=['POST'])
def recomendar():
    try:
        # Obtener datos del formulario
        hora = request.form['hora'].lower()
        plan = request.form['plan'].lower()
        
        # Determinar qué campo de lugar usar
        if plan == "comer":
            lugar = request.form['lugar_comer'].lower()
        else:
            lugar = request.form['lugar_actividad'].lower()
        
        presupuesto = request.form['presupuesto'].lower()
        
        print(f"Debug: hora={hora}, plan={plan}, lugar={lugar}, presupuesto={presupuesto}")
        
        # Obtener recomendaciones
        sugerencias = recomendar_lugares(lugar, presupuesto)
        
        return render_template('resultados.html', 
                             sugerencias=sugerencias,
                             lugar=lugar,
                             presupuesto=presupuesto,
                             hora=hora)
    
    except Exception as e:
        print(f"Error: {e}")
        return "Error al procesar la solicitud. Por favor intenta nuevamente."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)