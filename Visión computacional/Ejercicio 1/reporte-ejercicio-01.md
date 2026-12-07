# Reporte — Ejercicio 01: Cambiar la imagen de predicción en YOLO

## 1. Trabajo realizado

Se ejecutó una copia de la notebook `13 YOLO ultralytics.ipynb`, guardada
como `ejercicio-01-yolo.ipynb`, sobre un runtime de **Google Colab**
conectado desde VS Code con la extensión de Colab. Los archivos se
procesaron en `/content/` del servidor de Colab. El runtime asignado fue de
**CPU** (AMD EPYC 7B12, 2 núcleos, 12.7 GB de RAM; Ultralytics 8.4.230,
Python 3.13, torch 2.14.1+cpu), no de GPU. La notebook original del
repositorio no se modificó.

El experimento tuvo dos etapas:

1. **Corrida original (Parte A):** la notebook tal como está. Inferencia por
   CLI con `yolov8n.pt` sobre `zidane.jpg`, entrenamiento de 3 épocas en
   `coco128.yaml` y predicción con `model(...)` sobre `bus.jpg`.
2. **Corrida modificada (Parte B):** las mismas dos predicciones con un solo
   cambio, la fuente de la imagen, que en ambas pasa a ser `mi_foto.jpg`
   (una calle del centro vista desde un puente peatonal, con autos, peatones,
   semáforos, botes de basura y letreros de comercios). La foto está en
   `images/mi_foto.jpg` y se pasa por su URL pública de GitHub, porque el
   runtime de Colab no ve los archivos locales. Se mantuvieron el modelo
   `yolov8n.pt`, `epochs=3` y `coco128.yaml`.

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
| `zidane.jpg` | CLI, `yolov8n.pt` | person 0.84, person 0.82, tie 0.29 | 3 | `runs/detect/predict` |
| `bus.jpg` | `model(...)` tras 3 épocas | bus 0.87, person 0.83, person 0.83, person 0.78 | 4 | `runs/detect/predict-2` |
| `mi_foto.jpg` | CLI, `yolov8n.pt` | car 0.80, car 0.69, car 0.61, car 0.33, traffic light 0.35 | 5 | `runs/detect/predict-3` |
| `mi_foto.jpg` | `model(...)` tras 3 épocas | car 0.79, car 0.73, car 0.42, car 0.32, bus 0.31, traffic light 0.31 | 6 | `runs/detect/predict-2` |

Entrenamiento de 3 épocas en `coco128` (128 imágenes, 929 objetos), en CPU:

| Época | box_loss | cls_loss | Precisión | Recall | mAP50 | mAP50-95 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 1.175 | 1.381 | 0.653 | 0.568 | 0.633 | 0.471 |
| 2 | 1.194 | 1.310 | 0.634 | 0.600 | 0.665 | 0.493 |
| 3 | 1.175 | 1.279 | 0.661 | 0.612 | 0.673 | 0.499 |
| **best.pt** | — | — | **0.674** | **0.611** | **0.673** | **0.500** |

Las 3 épocas tardaron 0.074 h (unos 4.4 minutos). En la validación final,
las clases que aparecen en mi foto quedaron así: `person` mAP50 0.761,
`bus` 0.727, `car` 0.310 (recall 0.239) y `traffic light` 0.178
(recall 0.143).

`model(...)` guardó la predicción del bus y la de mi foto en la misma
carpeta `predict-2`, porque las dos llamadas se hicieron con el mismo
objeto `model` en la misma sesión; la imagen del bus se mostró y se guardó
antes de que se sobrescribiera la carpeta.

---

## 3. Respuestas a las Preguntas

### Pregunta 1: ¿Qué clases detectó YOLO en las fotos de Ultralytics y cuáles en la tuya?

**Respuesta:**
En las fotos de Ultralytics, YOLO detectó solo tres clases:

- **`zidane.jpg`:** 2 `person` (0.84 y 0.82) y 1 `tie` (0.29) sobre la
  corbata de Zidane. La corbata de la otra persona no se marcó.
- **`bus.jpg`:** 1 `bus` (0.87) y 3 `person` (0.83, 0.83 y 0.78). La cuarta
  persona, cortada en el borde izquierdo, no se detectó.

En **mi foto**, las clases fueron `car`, `traffic light` y, solo con el
modelo reentrenado, `bus`:

- **CLI (`yolov8n.pt` preentrenado):** 4 `car` (0.80, 0.69, 0.61 y 0.33) y
  1 `traffic light` (0.35).
- **`model(...)` tras 3 épocas:** 4 `car` (0.79, 0.73, 0.42 y 0.32), 1 `bus`
  (0.31) y 1 `traffic light` (0.31).

Los cuatro autos sí son autos: el auto blanco autónomo en primer plano, el
gris estacionado junto a la banqueta, el que circula en el carril central y
uno más al fondo. En cambio, la caja de `traffic light` no está sobre un
semáforo: está sobre un **letrero naranja** colgado frente a la tienda de
licores. Es un falso positivo; los semáforos reales, al fondo de la calle,
no se detectaron.

---

### Pregunta 2: ¿Algún objeto evidente de tu foto no salió etiquetado? ¿Por qué podría pasar?

**Respuesta:**
Sí, varios, por tres razones distintas:

- **Objetos chicos:** en las banquetas hay varias **personas** y al fondo
  hay más **autos** y **semáforos**, y `yolov8n` no marcó ninguno. La foto
  está tomada desde un puente: las personas miden pocos píxeles y la imagen
  se reduce a 640×480 antes de entrar a la red, así que les quedan muy pocos
  rasgos. El reto 4.2 lo confirma: el modelo más grande `yolov8s` sí
  encontró 3 `person`.
- **Clases que no están en COCO:** los **botes de basura** azules, la
  **parada de autobús**, las **escaleras de emergencia**, los **letreros**
  ("HOTEL", "McALPIN", "BOBA GUYS") y los **edificios** no tienen clase en
  COCO, así que YOLO no puede etiquetarlos aunque se vean con claridad.
- **Umbral de confianza:** solo se dibujan las cajas con `conf ≥ 0.25`. El
  auto del fondo quedó en 0.32–0.33, apenas arriba del umbral; objetos
  parecidos con una confianza un poco menor se descartaron.

---

### Pregunta 3: ¿La predicción de la celda CLI y la de `model(...)` coinciden sobre tu misma imagen?

**Respuesta:**
**No del todo.** Coinciden en lo principal (los mismos 4 `car` y el
`traffic light` en el mismo letrero), pero difieren en dos cosas:

1. **Una caja extra:** `model(...)` agrega un `bus` (0.31) sobre el auto
   blanco autónomo, que ya estaba marcado como `car`. El sensor del techo
   y su forma alta lo hacen parecido a un vehículo más grande.
2. **Las confianzas cambian:** el auto blanco baja de 0.61 a 0.32, mientras
   que el auto central sube de 0.69 a 0.73 y el del fondo de 0.33 a 0.42.

La causa es que las dos celdas no usan los mismos pesos. La CLI usa
`yolov8n.pt` tal como viene, preentrenado en COCO completo; `model(...)`
usa ese modelo **después** de las 3 épocas de fine-tuning en `coco128`.
Ese entrenamiento corto mueve un poco los pesos, sobre todo en clases con
pocos ejemplos en `coco128`: en la validación, `car` quedó con un recall
de solo 0.239, lo que es consistente con la confianza más baja del auto
blanco.

---

## 4. Retos Opcionales

### 4.1. Umbral más estricto (`conf=0.7`)

Con `conf=0.7` y el mismo `yolov8n.pt`, sobre mi foto queda **solo 1 `car`**
(el gris estacionado, que tenía 0.80). Desaparecen los otros tres autos
(0.69, 0.61 y 0.33) y el falso `traffic light` (0.35). Subir el umbral
elimina el falso positivo, pero también tres autos verdaderos.

### 4.2. Modelo más grande (`yolov8s.pt`)

Cambiando solo el modelo a `yolov8s.pt` (11.2 M de parámetros contra 3.2 M
de `yolov8n`), la predicción fue **3 `person`, 4 `car` y 1
`potted plant`**. Aparecen tres personas que `yolov8n` no marcó y
desaparece el falso `traffic light`. La inferencia tardó 304.8 ms contra
110 ms de `yolov8n`.

---

## 5. Evidencias

Capturas en `images/`:

| Figura | Archivo | Contenido |
|---|---|---|
| 1 | `images/01_colab.png` | Notebook en VS Code conectada al runtime de Colab y salida de `ultralytics.checks()` (CPU) |
| 2 | `images/02_zidane.jpg` | Predicción original sobre `zidane.jpg` |
| 3 | `images/03_bus.jpg` | Predicción original sobre `bus.jpg` |
| 4 | `images/04_mi_foto_cli.jpg` | Predicción CLI sobre `mi_foto.jpg` |
| 5 | `images/05_mi_foto_model.jpg` | Predicción con `model(...)` sobre `mi_foto.jpg` |

Las salidas completas de cada celda (texto e imágenes) están guardadas en
`ejercicio-01-yolo.ipynb`.
