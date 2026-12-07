# Reporte — Ejercicio 01: Cambiar la imagen de predicción en YOLO

> **Pendiente de completar con la corrida en Colab.** Los campos marcados
> con `⟨…⟩` se llenan con lo que imprima Ultralytics y con las imágenes de
> `runs/detect/`. Borrar esta nota al terminar.

## 1. Trabajo realizado

Se ejecutó en **Google Colab** (GPU T4) una copia de la notebook
`13 YOLO ultralytics.ipynb`, guardada como `ejercicio-01-yolo.ipynb`. La
notebook original del repositorio no se modificó.

El experimento tuvo dos etapas:

1. **Corrida original (Parte A):** la notebook tal como está. Inferencia por
   CLI con `yolov8n.pt` sobre `zidane.jpg`, entrenamiento de 3 épocas en
   `coco128.yaml` y predicción con `model(...)` sobre `bus.jpg`.
2. **Corrida modificada (Parte B):** las mismas dos predicciones con un solo
   cambio, la fuente de la imagen, que en ambas pasa a ser `mi_foto.jpg`
   (una calle del centro vista desde un puente peatonal, con autos, peatones,
   semáforos, botes de basura y letreros de comercios). La foto está en
   `images/mi_foto.jpg` y se pasa por su URL pública de GitHub, porque el
   runtime de Colab no ve los archivos locales.
   Se mantuvieron el modelo `yolov8n.pt`, `epochs=3` y `coco128.yaml`.

Cambio de código (lo único que se modificó; `URL` es la dirección de
`images/mi_foto.jpg` en `raw.githubusercontent.com`):

```python
# CLI
!yolo predict model=yolov8n.pt source='https://ultralytics.com/images/zidane.jpg'   # original
!yolo predict model=yolov8n.pt source='URL/mi_foto.jpg'                             # modificado

# Python
model('https://ultralytics.com/images/bus.jpg', save=True)   # original
model('URL/mi_foto.jpg', save=True)                           # modificado
```

---

## 2. Resultados obtenidos

| Imagen | Predicción | Clases detectadas (confianza) | Cajas | Carpeta de salida |
|---|---|---|:---:|---|
| `zidane.jpg` | CLI, `yolov8n.pt` | ⟨p. ej. person 0.xx, …⟩ | ⟨n⟩ | `runs/detect/⟨predict⟩` |
| `bus.jpg` | `model(...)` tras 3 épocas | ⟨…⟩ | ⟨n⟩ | `runs/detect/⟨predict2⟩` |
| `mi_foto.jpg` | CLI, `yolov8n.pt` | ⟨…⟩ | ⟨n⟩ | `runs/detect/⟨…⟩` |
| `mi_foto.jpg` | `model(...)` tras 3 épocas | ⟨…⟩ | ⟨n⟩ | `runs/detect/⟨…⟩` |

Entrenamiento de 3 épocas en `coco128`: mAP50 final ⟨…⟩, mAP50-95 ⟨…⟩,
tiempo ⟨…⟩ en GPU ⟨T4⟩.

---

## 3. Respuestas a las Preguntas

### Pregunta 1: ¿Qué clases detectó YOLO en las fotos de Ultralytics y cuáles en la tuya?

**Respuesta:**
⟨En `zidane.jpg`: clases y número de cajas. En `bus.jpg`: clases y número
de cajas. En `mi_foto.jpg`: clases y número de cajas. Nombrar clases
concretas de COCO, no "detectó cosas".⟩

---

### Pregunta 2: ¿Algún objeto evidente de tu foto no salió etiquetado? ¿Por qué podría pasar?

**Respuesta:**
⟨Nombrar el objeto que no salió y elegir la causa que aplique:⟩

- **Clase fuera de COCO:** YOLOv8 preentrenado solo conoce las 80 clases
  de COCO; un objeto sin clase propia (⟨ejemplo de la foto⟩) no puede
  etiquetarse aunque se vea con claridad.
- **Objeto chico o recortado:** la imagen se reescala a 640 px; un objeto
  pequeño o cortado por el borde deja pocos rasgos para la red.
- **Umbral de confianza:** por defecto solo se dibujan cajas con
  `conf ≥ 0.25`; una detección más débil se descarta.

---

### Pregunta 3: ¿La predicción de la celda CLI y la de `model(...)` coinciden sobre tu misma imagen?

**Respuesta:**
⟨Sí / No, con las clases y confianzas de cada una.⟩

La celda CLI usa los pesos `yolov8n.pt` preentrenados en COCO, mientras
que `model(...)` usa ese mismo modelo **después** de las 3 épocas de
fine-tuning en `coco128`. Si las cajas o las confianzas difieren, la causa
es ese entrenamiento corto, que mueve un poco los pesos; si coinciden, es
porque 3 épocas sobre 128 imágenes casi no alteran lo aprendido en COCO.

---

## 4. Retos Opcionales

### 4.1. Umbral más estricto (`conf=0.7`)

⟨Cajas con `conf=0.25` frente a `conf=0.7`: cuáles desaparecen y con qué
confianza estaban.⟩

### 4.2. Modelo más grande (`yolov8s.pt`)

⟨Objetos que aparecen con `yolov8s` y que `yolov8n` se saltó, o confirmar
que no cambió.⟩

---

## 5. Evidencias

Capturas en `images/`:

| Figura | Archivo | Contenido |
|---|---|---|
| 1 | `images/01_colab_gpu.png` | Entorno de Colab con GPU (menú Runtime o `ultralytics.checks()`) |
| 2 | `images/02_zidane.jpg` | Predicción original sobre `zidane.jpg` |
| 3 | `images/03_bus.jpg` | Predicción original sobre `bus.jpg` |
| 4 | `images/04_mi_foto_cli.jpg` | Predicción CLI sobre `mi_foto.jpg` |
| 5 | `images/05_mi_foto_model.jpg` | Predicción con `model(...)` sobre `mi_foto.jpg` |
| 6 | `images/06_reto_conf07.jpg` | Reto: `conf=0.7` (opcional) |
