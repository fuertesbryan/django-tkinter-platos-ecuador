from platos_app.models import PlatoTipico

PlatoTipico.objects.all().delete()

# Platos de la Costa
platos_data = [
    {
        'nombre': 'Ceviche de Camarón',
        'region': 'COSTA',
        'descripcion': 'Delicioso platillo costeño preparado con camarones frescos marinados en limón, acompañado de cebolla morada, tomate, cilantro y chips de verde.',
        'ingredientes': 'Camarones, limón, cebolla morada, tomate, cilantro, sal, pimienta, chips de plátano verde',
        'precio_aproximado': 12.50,
        'tiempo_preparacion': 30,
        'dificultad': 'MEDIA',
        'es_vegetariano': False
    },
    {
        'nombre': 'Encebollado',
        'region': 'COSTA',
        'descripcion': 'Sopa tradicional de la costa ecuatoriana, considerada el mejor remedio para la resaca. Preparada con pescado albacora, yuca y encurtido de cebolla.',
        'ingredientes': 'Pescado albacora, yuca, cebolla paiteña, tomate, limón, cilantro, ají',
        'precio_aproximado': 5.00,
        'tiempo_preparacion': 60,
        'dificultad': 'MEDIA',
        'es_vegetariano': False
    },
    {
        'nombre': 'Corvina Frita',
        'region': 'COSTA',
        'descripcion': 'Pescado corvina frito acompañado de arroz, menestra de lentejas y patacones. Un clásico de la gastronomía costeña.',
        'ingredientes': 'Corvina, arroz, lentejas, plátano verde, aceite, ajo, comino',
        'precio_aproximado': 8.00,
        'tiempo_preparacion': 45,
        'dificultad': 'FACIL',
        'es_vegetariano': False
    },
    
    # Platos de la Sierra
    {
        'nombre': 'Locro de Papa',
        'region': 'SIERRA',
        'descripcion': 'Sopa cremosa tradicional de la sierra ecuatoriana preparada con papas, queso y aguacate. Perfecta para los días fríos de Quito.',
        'ingredientes': 'Papa, queso, leche, cebolla blanca, ajo, achiote, aguacate, cilantro',
        'precio_aproximado': 4.50,
        'tiempo_preparacion': 40,
        'dificultad': 'FACIL',
        'es_vegetariano': True
    },
    {
        'nombre': 'Hornado',
        'region': 'SIERRA',
        'descripcion': 'Cerdo horneado durante varias horas hasta obtener una carne jugosa y una piel crujiente. Acompañado de mote, llapingachos y ensalada.',
        'ingredientes': 'Cerdo, ajo, comino, chicha, sal, mote, papa, cebolla',
        'precio_aproximado': 6.00,
        'tiempo_preparacion': 240,
        'dificultad': 'DIFICIL',
        'es_vegetariano': False
    },
    {
        'nombre': 'Fritada',
        'region': 'SIERRA',
        'descripcion': 'Carne de cerdo frita en su propia grasa, servida con mote, tostado, plátano maduro y curtido de cebolla y tomate.',
        'ingredientes': 'Carne de cerdo, ajo, comino, cebolla, mote, maíz tostado, plátano maduro',
        'precio_aproximado': 5.50,
        'tiempo_preparacion': 90,
        'dificultad': 'MEDIA',
        'es_vegetariano': False
    },
    {
        'nombre': 'Cuy Asado',
        'region': 'SIERRA',
        'descripcion': 'Platillo tradicional andino de cuy asado servido con papas y salsa de maní. Considerado un manjar en celebraciones especiales.',
        'ingredientes': 'Cuy, ajo, comino, ají, papa, maní, leche, cebolla',
        'precio_aproximado': 15.00,
        'tiempo_preparacion': 60,
        'dificultad': 'MEDIA',
        'es_vegetariano': False
    },
    
    # Platos de la Amazonía
    {
        'nombre': 'Maito de Tilapia',
        'region': 'AMAZONIA',
        'descripcion': 'Pescado envuelto en hojas de bijao y asado al carbón. Una técnica ancestral que da un sabor único al pescado.',
        'ingredientes': 'Tilapia, hoja de bijao, sal, ajo, cebolla, pimiento, yuca',
        'precio_aproximado': 7.00,
        'tiempo_preparacion': 50,
        'dificultad': 'MEDIA',
        'es_vegetariano': False
    },
    {
        'nombre': 'Chicha de Yuca',
        'region': 'AMAZONIA',
        'descripcion': 'Bebida tradicional fermentada preparada con yuca. Es parte fundamental de la cultura gastronómica amazónica.',
        'ingredientes': 'Yuca, agua, azúcar',
        'precio_aproximado': 2.50,
        'tiempo_preparacion': 4320,
        'dificultad': 'MEDIA',
        'es_vegetariano': True
    },
    
    # Platos Insulares
    {
        'nombre': 'Langosta de Galápagos',
        'region': 'INSULAR',
        'descripcion': 'Langosta fresca de Galápagos preparada a la parrilla con mantequilla de ajo. Un manjar del archipiélago.',
        'ingredientes': 'Langosta, mantequilla, ajo, limón, perejil, sal, pimienta',
        'precio_aproximado': 25.00,
        'tiempo_preparacion': 30,
        'dificultad': 'FACIL',
        'es_vegetariano': False
    },
    {
        'nombre': 'Ceviche de Camarón de Galápagos',
        'region': 'INSULAR',
        'descripcion': 'Versión insular del ceviche con camarones locales y un toque especial de maracuyá.',
        'ingredientes': 'Camarones de Galápagos, limón, cebolla, tomate, maracuyá, cilantro',
        'precio_aproximado': 18.00,
        'tiempo_preparacion': 25,
        'dificultad': 'FACIL',
        'es_vegetariano': False
    },
]

# Crear los platos
for plato_data in platos_data:
    plato = PlatoTipico.objects.create(**plato_data)
    print(f"Creado: {plato.nombre}")
