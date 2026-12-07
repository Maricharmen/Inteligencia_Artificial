"""Agente ReAct que demuestra enunciados con Lean.

- formalize.py: Gemini traduce el enunciado a Lean 4 y a una propiedad para SymPy.
- prompt.py:    instrucciones, herramientas y formato
                Thought / Action / Action Input / Observation / Final Answer.
- parse.py:     lee cada vuelta del modelo (acción y entrada, o respuesta final).
- loop.py:      busca contraejemplos y luego corre el bucle con buscar_teoria,
                buscar_lema, calcular, buscar_contraejemplo y verificar_lean.
                Nunca declara "verificado" sin LeanResult.ok == True.
"""
