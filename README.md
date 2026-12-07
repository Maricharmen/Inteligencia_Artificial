# Inteligencia Artificial — entregas del curso

Ejercicios y proyecto final del curso de Inteligencia Artificial. Cada
ejercicio está en la carpeta de su tema, con el enunciado
(`ejercicio-0N.md`), la solución y el reporte o PDF de entrega.

## Ejercicios

| Ejercicio | Tema | Carpeta | Entrega |
|---|---|---|---|
| Ejercicio_1 | Conceptos básicos de IA | [Conceptos Básicos de IA/Ejercicio 1](Conceptos%20Básicos%20de%20IA/Ejercicio%201) | [PDF](Conceptos%20Básicos%20de%20IA/Ejercicio%201/Ejercicio%2001%20Respuesta.pdf) |
| Ejercicio_2 | Agentes: cueva del Wumpus | [Agentes/Ejercicio 1](Agentes/Ejercicio%201) | [PDF](Agentes/Ejercicio%201/Ejercicio1_Agentes_AI.pdf), [mapa YAML](Agentes/Ejercicio%201/mi_cueva_4x4.yaml) |
| Ejercicio_3 | Agentes: descripciones PEAS | [Agentes/Ejercicio 2](Agentes/Ejercicio%202) | [PDF](Agentes/Ejercicio%202/Ejercicio2_Agentes_AI.pdf) |
| Ejercicio_4 | Búsqueda no informada | [Búsqueda No Informada/Ejercicio 1](Búsqueda%20No%20Informada/Ejercicio%201) | [PDF](Búsqueda%20No%20Informada/Ejercicio%201/Ejercicio1_BusquedaNoInformada.pdf) |
| Ejercicio_5 | Búsqueda informada | [Búsqueda Informada/Ejercicio 1](Búsqueda%20Informada/Ejercicio%201) | [PDF](Búsqueda%20Informada/Ejercicio%201/Ejercicio1_BusquedaInformada.pdf) |
| Ejercicio_6 | Perceptrón multicapa | [Perceptrón multicapa/Ejercicio 1](Perceptrón%20multicapa/Ejercicio%201) | [PDF](Perceptrón%20multicapa/Ejercicio%201/Ejercicio1_PerceptronMulticapa.pdf), [reporte](Perceptrón%20multicapa/Ejercicio%201/reporte-ejercicio-01.md) |
| Ejercicio_7 | Clustering con k-medias | [Clustering K-medias/Ejercicio 1](Clustering%20K-medias/Ejercicio%201) | [notebook](Clustering%20K-medias/Ejercicio%201/E1_K-medias.ipynb), [PDF](Clustering%20K-medias/Ejercicio%201/Ejercicio1_ClusteringK-medias.pdf), [reporte](Clustering%20K-medias/Ejercicio%201/reporte-ejercicio-01.md) |
| Ejercicio_8 | Q-learning (Cliff Walking) | [Q-learning/Ejercicio 1](Q-learning/Ejercicio%201) | [código](Q-learning/Ejercicio%201/solucion-01), [reporte](Q-learning/Ejercicio%201/reporte-ejercicio-01.md) |
| Ejercicio_9 | Razonamiento lógico | [Razonamiento Logico/Ejercicio 1](Razonamiento%20Logico/Ejercicio%201) | [código](Razonamiento%20Logico/Ejercicio%201/solucion-01), [reporte](Razonamiento%20Logico/Ejercicio%201/reporte-ejercicio-01.md) |
| Ejercicio_10 | Visión computacional (YOLO) | [Visión computacional/Ejercicio 1](Visión%20computacional/Ejercicio%201) | [notebook](Visión%20computacional/Ejercicio%201/ejercicio-01-yolo.ipynb), [PDF](Visión%20computacional/Ejercicio%201/Ejercicio1_VisionComputacional.pdf), [reporte](Visión%20computacional/Ejercicio%201/reporte-ejercicio-01.md) |

## Proyecto final

[Proyecto final/agente-teoria-numeros](Proyecto%20final/agente-teoria-numeros):
sistema RAG (Streamlit + FastAPI + ChromaDB + Google AI) con un agente que
verifica demostraciones de teoría de números en Lean 4. Instrucciones en su
[README](Proyecto%20final/agente-teoria-numeros/README.md) y reporte en
[docs/REPORTE_ENTREGA.pdf](Proyecto%20final/agente-teoria-numeros/docs/REPORTE_ENTREGA.pdf).

## Entorno

Los ejercicios en Python usan el `requirements.txt` de la raíz (y, en
algunos, el `requirements.txt` de su carpeta `project/`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
