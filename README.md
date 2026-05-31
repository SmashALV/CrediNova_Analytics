# Analítica Big Data para Evaluación Predictiva del Riesgo Crediticio

Proyecto de analítica de datos aplicado al sector financiero, orientado a mejorar el proceso de evaluación del riesgo crediticio mediante análisis descriptivo, modelo predictivo, visualización en Power BI e interfaz interactiva en Streamlit.

---

## 1. Descripción del proyecto

Este proyecto desarrolla una solución de analítica Big Data para apoyar la evaluación del riesgo crediticio en una entidad financiera. El objetivo es analizar información histórica de solicitudes de crédito, identificar patrones de incumplimiento, construir un modelo predictivo simple y generar un score crediticio que permita clasificar a los clientes según su nivel de riesgo.

La propuesta integra técnicas de limpieza de datos, análisis exploratorio, machine learning, dashboards de monitoreo y una interfaz web donde se pueden ingresar datos de un solicitante para obtener una predicción automática.

El proyecto también incluye una visión de mejora del proceso de negocio, pasando de una evaluación crediticia tradicional a un proceso basado en datos, analítica predictiva y monitoreo preventivo.

---

## 2. Problema de negocio

En muchas entidades financieras, la evaluación crediticia se apoya en procesos manuales, revisión documental y criterios tradicionales. Esto puede generar:

* Demoras en la aprobación o rechazo de solicitudes.
* Subjetividad en la toma de decisiones.
* Limitada capacidad para anticipar incumplimientos.
* Falta de monitoreo preventivo del riesgo.
* Dificultad para visualizar indicadores clave del proceso.

Ante esta situación, se propone una solución basada en datos que permita estimar la probabilidad de incumplimiento de un cliente y apoyar la toma de decisiones crediticias.

---

## 3. Objetivo general

Desarrollar una solución de analítica Big Data para mejorar la evaluación del riesgo crediticio en una entidad financiera, mediante la preparación de datos, análisis descriptivo, construcción de un modelo predictivo, generación de score crediticio, visualización de indicadores y desarrollo de una interfaz de predicción.

---

## 4. Objetivos específicos

* Analizar el proceso tradicional de evaluación crediticia y sus principales limitaciones.
* Preparar y limpiar un dataset relacionado con solicitudes de crédito.
* Realizar análisis exploratorio univariado y multivariado.
* Identificar variables relevantes asociadas al riesgo de incumplimiento.
* Construir un modelo predictivo simple de clasificación.
* Evaluar el desempeño del modelo mediante métricas básicas.
* Generar una probabilidad de default y un score crediticio.
* Diseñar archivos de salida para Power BI.
* Construir un dashboard de monitoreo del riesgo crediticio.
* Crear una interfaz en Streamlit para realizar predicciones automáticas.

---

## 5. Dataset utilizado

El proyecto utiliza como base el dataset público **Home Credit Default Risk**, disponible en Kaggle.

Este dataset contiene información histórica de solicitudes crediticias, datos socioeconómicos, historial financiero y comportamiento de pago de clientes.

### Archivo principal utilizado

```text
application_train.csv
```

Este archivo contiene la variable objetivo:

```text
TARGET
```

Interpretación:

```text
TARGET = 0 → Cliente sin incumplimiento
TARGET = 1 → Cliente con incumplimiento o default
```

### Nota sobre el dataset

El dataset completo no se incluye en este repositorio debido a su tamaño. Para ejecutar el proyecto completo, se debe descargar desde Kaggle y colocar los archivos en:

```text
data/raw/
```

Se puede incluir una muestra reducida en:

```text
data/sample/
```

---

## 6. Estructura del proyecto

```text
AnaliticaBigData/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   │   └── archivos originales del dataset
│   │
│   ├── processed/
│   │   ├── credit_risk_clean.csv
│   │   └── credit_risk_predictions.csv
│   │
│   ├── dashboard/
│   │   ├── dashboard_calidad_datos.csv
│   │   ├── dashboard_creditos.csv
│   │   ├── dashboard_decisiones.csv
│   │   ├── dashboard_matriz_confusion.csv
│   │   ├── dashboard_metricas_modelo.csv
│   │   ├── dashboard_resumen_riesgo.csv
│   │   └── resumen_dataset.csv
│   │
│   └── sample/
│       └── application_train_sample.csv
│
├── dashboard/
│   └── powerbi/
│       └── dashboard_riesgo_crediticio.pbix
│
├── models/
│   ├── credit_risk_pipeline.joblib
│   ├── feature_columns.json
│   └── metrics.json
│
├── notebooks/
│   ├── 01_carga_y_calidad_datos.ipynb
│   ├── 02_eda_descriptivo.ipynb
│   ├── 03_modelo_predictivo.ipynb
│   └── 04_exportacion_powerbi.ipynb
│
├── reports/
│   ├── figures/
│   └── tables/
│
├── src/
│   ├── preprocessing.py
│   ├── features.py
│   ├── train_model.py
│   └── predict.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 7. Flujo general del proyecto

```text
Dataset crediticio
        ↓
Carga y revisión de calidad de datos
        ↓
Limpieza y creación de variables
        ↓
Análisis exploratorio descriptivo
        ↓
Entrenamiento de modelo predictivo
        ↓
Generación de probabilidad de default
        ↓
Creación de score crediticio
        ↓
Exportación para Power BI
        ↓
Dashboard de monitoreo
        ↓
Interfaz de predicción en Streamlit
```

---

## 8. Notebooks del proyecto

### 01_carga_y_calidad_datos.ipynb

Este cuaderno realiza la carga inicial del dataset y evalúa la calidad de los datos.

Incluye:

* Carga de `application_train.csv`.
* Revisión de estructura del dataset.
* Identificación de valores nulos.
* Detección de duplicados.
* Revisión de la variable objetivo `TARGET`.
* Creación de variables iniciales.
* Exportación de la base limpia.

Salidas principales:

```text
data/processed/credit_risk_clean.csv
data/dashboard/dashboard_calidad_datos.csv
data/dashboard/resumen_dataset.csv
```

---

### 02_eda_descriptivo.ipynb

Este cuaderno desarrolla el análisis exploratorio de datos.

Incluye:

* Análisis univariado.
* Análisis multivariado.
* Distribución de variables numéricas.
* Análisis de variables categóricas.
* Relación entre variables y el incumplimiento.
* Gráficos descriptivos.
* Hallazgos principales del comportamiento crediticio.

Ejemplos de análisis:

* Distribución de ingresos.
* Distribución del monto del crédito.
* Edad de los solicitantes.
* Tasa de default por tipo de ingreso.
* Tasa de default por nivel educativo.
* Relación entre crédito e ingreso.

---

### 03_modelo_predictivo.ipynb

Este cuaderno construye un modelo predictivo simple para estimar el riesgo de incumplimiento.

Incluye:

* Selección de variables.
* División en entrenamiento y prueba.
* Preprocesamiento de variables numéricas y categóricas.
* Entrenamiento de un modelo de clasificación.
* Evaluación mediante métricas básicas.
* Generación de probabilidad de default.
* Creación de score crediticio.
* Clasificación de riesgo bajo, medio y alto.
* Exportación del modelo entrenado.

Salidas principales:

```text
models/credit_risk_pipeline.joblib
models/feature_columns.json
models/metrics.json
data/processed/credit_risk_predictions.csv
```

---

### 04_exportacion_powerbi.ipynb

Este cuaderno genera los archivos finales para Power BI.

Incluye:

* Carga de predicciones del modelo.
* Cálculo de métricas simples.
* Creación de archivo de métricas.
* Creación de matriz de confusión.
* Generación de resumen por nivel de riesgo.
* Generación de resumen por decisión sugerida.
* Exportación de tablas para dashboard.

Salidas principales:

```text
data/dashboard/dashboard_creditos.csv
data/dashboard/dashboard_metricas_modelo.csv
data/dashboard/dashboard_resumen_riesgo.csv
data/dashboard/dashboard_decisiones.csv
data/dashboard/dashboard_matriz_confusion.csv
```

---

## 9. Modelo predictivo

El problema se aborda como una tarea de clasificación binaria.

Variable objetivo:

```text
TARGET
```

Clases:

```text
0 → Cliente sin incumplimiento
1 → Cliente con incumplimiento
```

Modelo base utilizado:

```text
Regresión logística
```

La regresión logística se utiliza como modelo inicial porque es simple, interpretable y adecuada para establecer una línea base en problemas de clasificación crediticia.

---

## 10. Métricas de evaluación

El modelo se evalúa mediante métricas simples:

| Métrica             | Descripción                                                                |
| ------------------- | -------------------------------------------------------------------------- |
| Accuracy            | Porcentaje total de predicciones correctas                                 |
| Precision           | Proporción de clientes predichos como riesgosos que realmente incumplieron |
| Recall              | Proporción de clientes incumplidos que fueron detectados por el modelo     |
| F1-score            | Balance entre precision y recall                                           |
| ROC-AUC             | Capacidad del modelo para separar clientes con y sin incumplimiento        |
| Matriz de confusión | Comparación entre valores reales y predichos                               |

Estas métricas se exportan al archivo:

```text
data/dashboard/dashboard_metricas_modelo.csv
```

---

## 11. Score crediticio

A partir de la probabilidad de incumplimiento generada por el modelo, se calcula un score crediticio simple:

```text
Score Crediticio = (1 - Probabilidad de Default) × 1000
```

Interpretación:

```text
Score alto → Menor riesgo
Score bajo → Mayor riesgo
```

También se clasifica al cliente en niveles de riesgo:

```text
Probabilidad < 0.25 → Riesgo bajo
Probabilidad entre 0.25 y 0.50 → Riesgo medio
Probabilidad >= 0.50 → Riesgo alto
```

---

## 12. Decisión sugerida

Según el nivel de riesgo, se propone una decisión de negocio:

| Nivel de riesgo | Decisión sugerida              |
| --------------- | ------------------------------ |
| Riesgo bajo     | Aprobar automáticamente        |
| Riesgo medio    | Enviar a revisión asistida     |
| Riesgo alto     | Rechazar o solicitar garantías |

Esta decisión no reemplaza al analista de riesgos, sino que funciona como apoyo analítico para mejorar la toma de decisiones.

---

## 13. Dashboard en Power BI

El proyecto incluye archivos preparados para construir un dashboard en Power BI.

Tablas utilizadas:

```text
dashboard_creditos.csv
dashboard_decisiones.csv
dashboard_matriz_confusion.csv
dashboard_metricas_modelo.csv
dashboard_resumen_riesgo.csv
dashboard_calidad_datos.csv
resumen_dataset.csv
```

### Páginas sugeridas del dashboard

1. **Resumen ejecutivo**

   * Total de solicitudes evaluadas.
   * Probabilidad promedio de default.
   * Score promedio.
   * Clientes por nivel de riesgo.
   * Monto de crédito en riesgo alto.

2. **Perfil de solicitantes**

   * Distribución por edad.
   * Ingresos promedio.
   * Monto de crédito solicitado.
   * Tipo de ingreso.
   * Nivel educativo.
   * Estado familiar.

3. **Riesgo crediticio**

   * Riesgo por tipo de ingreso.
   * Riesgo por nivel educativo.
   * Score promedio por nivel de riesgo.
   * Clientes con mayor probabilidad de default.

4. **Evaluación del modelo**

   * Accuracy.
   * Precision.
   * Recall.
   * F1-score.
   * ROC-AUC.
   * Matriz de confusión.

5. **Cobranza preventiva**

   * Clientes de riesgo alto.
   * Monto total en riesgo.
   * Clientes enviados a revisión asistida.
   * Clientes sugeridos para rechazo o garantías.

6. **Calidad de datos**

   * Variables con valores nulos.
   * Porcentaje de completitud.
   * Registros analizados.
   * Resumen de calidad del dataset.

---

## 14. Interfaz en Streamlit

El proyecto incluye una interfaz simple en Streamlit que permite ingresar datos de un solicitante y obtener una predicción automática.

La interfaz devuelve:

```text
Probabilidad de default
Score crediticio
Nivel de riesgo
Decisión sugerida
```

Archivo principal:

```text
app/streamlit_app.py
```

Ejecutar la interfaz:

```bash
streamlit run app/streamlit_app.py
```

---

## 15. Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/USUARIO/AnaliticaBigData.git
cd AnaliticaBigData
```

### 2. Crear entorno virtual

En Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Descargar dataset

Descargar el dataset desde Kaggle:

```text
Home Credit Default Risk
```

Colocar los archivos en:

```text
data/raw/
```

Como mínimo, debe existir:

```text
data/raw/application_train.csv
```

### 5. Ejecutar notebooks en orden

```text
01_carga_y_calidad_datos.ipynb
02_eda_descriptivo.ipynb
03_modelo_predictivo.ipynb
04_exportacion_powerbi.ipynb
```

### 6. Abrir dashboard en Power BI

Abrir el archivo:

```text
dashboard/powerbi/dashboard_riesgo_crediticio.pbix
```

O importar manualmente los CSV desde:

```text
data/dashboard/
```

### 7. Ejecutar interfaz

```bash
streamlit run app/streamlit_app.py
```

---

## 16. Herramientas utilizadas

| Herramienta      | Uso                                          |
| ---------------- | -------------------------------------------- |
| Python           | Procesamiento, limpieza, análisis y modelado |
| Pandas           | Manipulación de datos                        |
| NumPy            | Operaciones numéricas                        |
| Scikit-learn     | Entrenamiento y evaluación del modelo        |
| Matplotlib       | Visualización exploratoria                   |
| Jupyter Notebook | Desarrollo documentado del análisis          |
| Power BI         | Dashboard ejecutivo                          |
| Streamlit        | Interfaz interactiva de predicción           |
| GitHub           | Versionamiento y portafolio                  |
| Bizagi Modeler   | Modelamiento del proceso AS-IS y TO-BE       |

---

## 17. Aplicación de Big Data en la empresa

La aplicación de Big Data permitiría a una entidad financiera integrar grandes volúmenes de información provenientes de distintas fuentes, como core bancario, burós de crédito, CRM, canales digitales, sistemas de cobranza y datos macroeconómicos.

Con esta integración, la empresa podría:

* Automatizar parte de la evaluación crediticia.
* Estimar la probabilidad de incumplimiento.
* Generar scores crediticios dinámicos.
* Detectar clientes con señales tempranas de mora.
* Mejorar la cobranza preventiva.
* Segmentar clientes según riesgo.
* Reducir pérdidas por incumplimiento.
* Fortalecer la toma de decisiones basada en datos.

---

## 18. Proceso AS-IS y TO-BE

El proyecto considera la mejora del proceso crediticio mediante dos enfoques:

### Proceso AS-IS

Representa el proceso tradicional de evaluación crediticia:

```text
Solicitud de crédito
↓
Validación de datos
↓
Evaluación tradicional de riesgo
↓
Aprobación o rechazo
↓
Seguimiento de pago
```

### Proceso TO-BE

Representa el proceso mejorado con analítica predictiva:

```text
Solicitud digital
↓
Validación automática de calidad de datos
↓
Modelo predictivo de riesgo
↓
Score crediticio
↓
Decisión asistida por analítica
↓
Dashboard de monitoreo
↓
Cobranza preventiva
```

---

## 19. Resultados esperados

Con esta solución se espera:

* Reducir la dependencia de evaluaciones completamente manuales.
* Mejorar la trazabilidad del proceso crediticio.
* Identificar segmentos de mayor riesgo.
* Estimar la probabilidad de default de nuevos solicitantes.
* Apoyar decisiones de aprobación, revisión o rechazo.
* Facilitar el monitoreo del riesgo mediante Power BI.
* Implementar una interfaz funcional para simulación de predicciones.

---

## 20. Limitaciones del proyecto

* El dataset utilizado es público y no pertenece a una entidad financiera peruana real.
* El modelo predictivo desarrollado es una versión inicial y simple.
* La decisión crediticia sugerida no reemplaza una evaluación formal de riesgos.
* No se incluyen datos personales reales ni información sensible.
* El dashboard depende de los archivos CSV generados previamente por los notebooks.
* El modelo puede mejorarse con algoritmos más avanzados y validación más profunda.

---

## 21. Mejoras futuras

* Incorporar modelos más avanzados como Random Forest, XGBoost o LightGBM.
* Realizar optimización de hiperparámetros.
* Implementar validación cruzada.
* Agregar explicabilidad del modelo mediante SHAP.
* Conectar la interfaz a una base de datos.
* Automatizar el pipeline de datos.
* Publicar la aplicación con Streamlit Cloud.
* Integrar el dashboard con fuentes de datos actualizables.
* Incorporar monitoreo de drift del modelo.
* Ampliar el análisis con variables macroeconómicas.

---

## 22. Autor

**Jose Fabrizzio Bustillos Rivera**

Proyecto desarrollado como evidencia de portafolio en analítica de datos, machine learning, visualización BI y transformación digital aplicada al sector financiero.

---

## 23. Licencia

Este proyecto se publica con fines académicos y de portafolio profesional.
El dataset original pertenece a sus respectivos autores y debe descargarse desde su fuente oficial.
