# España: Transición Energética y Descarbonización ⚡

Plataforma unificada en Python y Streamlit para la gestión de proyectos energéticos georreferenciados, inventario documental, programa cuántico de I+D y control de calidad mediante CI/CD.

## 📂 Estructura del Repositorio

```text
.
├── app.py                      # Aplicación principal en Streamlit (versión más completa; usar esta)
├── proyectos.csv               # Dataset de proyectos cargado por app.py (alternativas: proyectos_20_completos.csv, proyectos_ejemplo-v2.csv, proyectos_ejemplo.csv)
├── validate_dataset.py         # Suite de validación y control de calidad
├── requirements.txt            # Dependencias de Python
├── README.md                   # Documentación del proyecto
└── .github/
    └── workflows/
        └── validate.yml        # Flujo de CI/CD para GitHub Actions
```

## 🚀 Instalación y Ejecución Local

1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/tu-usuario/espana-descarbonizacion.git
   cd espana-descarbonizacion
   ```

2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar la suite de pruebas y validación**:
   ```bash
   python3 validate_dataset.py
   ```

4. **Lanzar la aplicación Streamlit**:
   ```bash
   streamlit run app.py
   ```

## 🌐 Publicación en Streamlit Community Cloud

1. Sube todos los archivos a un repositorio de **GitHub** (público o privado).
2. Entra en [Streamlit Community Cloud](https://share.streamlit.io/).
3. Conecta tu cuenta de GitHub y selecciona el repositorio.
4. Define el archivo de entrada como `app.py` y haz clic en **Deploy**.
