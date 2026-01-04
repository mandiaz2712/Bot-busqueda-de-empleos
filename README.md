# Bot de Búsqueda de Empleos en Python

Bot desarrollado en Python que automatiza la búsqueda, filtrado y notificación de ofertas laborales según criterios definidos por el usuario.

---

## Funcionalidades

- Scraping de ofertas de empleo desde múltiples fuentes  
- Comparación de ofertas según perfil profesional y CV  
- Envío automático de resultados por correo electrónico  
- Ejecución local en Windows mediante PowerShell  

---

## Estructura del proyecto

```text
job_bot/
├── sources/
│   ├── matcher.py
│   └── mailer.py
├── config.example.py
├── requirements.txt
└── README.md

### Instalación
  
  Clona el repositorio

git clone https://github.com/mandiaz2712/Bot-busqueda-de-empleos.git
cd Bot-busqueda-de-empleos

 Instala dependencias

pip install -r requirements.txt

#### Configuración

 cp config.example.py config.py

##### Ejecución

 python main.py

