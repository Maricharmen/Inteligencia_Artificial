"""Agente ReAct (fase 3), basado en `Agentic programming/project/react` del curso.

- prompt.py: instrucciones + descripción de herramientas + formato
  Pensamiento / Acción / Observación / Respuesta final.
- parse.py:  extrae la acción y sus argumentos (JSON) de la salida de Gemini.
- loop.py:   bucle hasta Respuesta final o max_pasos. Herramientas:
             buscar_teoria, buscar_lema, calc.* y verificar_lean.
             Nunca declara "demostrado" sin LeanResult.ok == True.
"""
