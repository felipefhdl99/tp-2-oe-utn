# Análisis de Datos Climáticos Globales 🌍🌡️

**Trabajo Práctico: Gestión Colaborativa, Control de Versiones y Organización Empresarial**
**Institución:** Universidad Tecnológica Nacional (UTN) - TUP A Distancia
**Cátedra:** Organización Empresarial

## 👥 Integrantes del Equipo (Célula de Desarrollo)
* Felipe Fernandez Hernando de Larramendi
* Luis Alfredo Suarez

## 🎯 Escenario Elegido
**Escenario A - Análisis de Datos Climáticos.**
Este proyecto consiste en el análisis de un conjunto de datos climáticos históricos para generar indicadores estadísticos básicos de temperatura (promedio, máxima y mínima) agrupados por año y por década, culminando en la generación de un gráfico evolutivo.

## 📊 Descripción del Dataset Utilizado
* **Fuente:** [Datahub.io - Global Temperature Anomalies](https://datahub.io/core/global-temp/_r/-/data/monthly.csv)
* **Contenido:** Registros históricos de anomalías de temperatura promedio global provenientes del análisis climático GISTEMP. Contiene datos estructurados mensualmente desde el año 1850 hasta la actualidad.
* **Formato:** CSV (`datasets.csv`).

## 📂 Estructura del Repositorio
El proyecto sigue las buenas prácticas de organización de directorios exigidas para asegurar la reproducibilidad:
* `/datos/`: Contiene el dataset original descargado dinámicamente (`datasets.csv`).
* `/scripts/`: Contiene el código fuente en Python (`main.py`) encargado del flujo ETL (Extracción, Transformación y Carga).
* `/resultados/`: Almacena los datos limpios y procesados (`resultados.csv`) y los gráficos generados (`gráfico _resultados.png`).

## 🚀 Instrucciones Básicas para Ejecutar el Script
Este proyecto está diseñado para ejecutarse fácilmente en un entorno de **Google Colab** o en cualquier entorno local con Python 3 instalado.

1. **Clonar el repositorio:**
```bash
git clone [https://github.com/felipefhdl99/tp-2-oe-utn.git](https://github.com/felipefhdl99/tp-2-oe-utn.git)
cd tp-2-oe-utn
```
2. **Instalar dependencias:**
El script utiliza las librerías pandas, requests y matplotlib. En Google Colab ya vienen preinstaladas. Si usas un entorno local, asegúrate de instalarlas con:
```bash
pip install pandas requests matplotlib
```
3. **Ejecutar el script principal:**
Posicionado en la raíz del repositorio, ejecuta el siguiente comando:
```bash
python scripts/main.py
```
4. **Revisar Resultados:**
Al finalizar la ejecución, los archivos resultados.csv y gráfico_resultados.png se habrán generado automáticamente en la carpeta /resultados/.

## 🔒 Como tarbajar desde Google Colab
Para poder trabajar desde Google Colab debemos generar un PAT (Personal Access Token) para poder hacer el push. 
Para esto debemos:
1. Entrar a github ir Settings -> Developer settings -> Personal access tokens -> Fine-grained tokens -> Generar nuevo token -> Elegir el repositorio sobre el cual queremos trabajar y en permisos seleccionar 'Contents'.
2. En Google Colab ir a Secrets -> Add new secret -> Ingresar el nombre de la variable de entorno (ej. TOKEN) y completar el valor.
3. Con el siguiente snippet cargamos el TOKEN como una variable de entorno.
```python
from google.colab import userdata
TOKEN = userdata.get('TOKEN')
```
4. Con el siguiente comando podemos hacer el push sin exponer nuestro token
```bash
!git push https://{TOKEN}@github.com/felipefhdl99/tp-2-oe-utn.git
```
