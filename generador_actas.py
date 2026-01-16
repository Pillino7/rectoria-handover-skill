import json
import os
import sys

def format_list(items):
    if not items or not isinstance(items, list):
        return " - Ninguno."
    return "\n".join([f" - {item}" for item in items])

def generate_rectoria_handover(data):
    """
    Genera un acta de entrega de rectoría basado en el modelo del Seminario Mayor.
    """
    # Validaciones básicas
    campos_requeridos = [
        'numero_acta', 'fecha', 'lugar', 'rector_saliente', 'rector_entrante', 'institucion', 
        'documentos_escritos', 'documentos_virtuales', 'sellos', 'circunscripciones',
        'organizacion_interna', 'direccion_espiritual', 'acompanamiento_psicologico',
        'fondo_economico', 'vehiculo', 'otros_activos'
    ]
    
    for campo in campos_requeridos:
        if campo not in data:
            raise ValueError(f"Falta el campo requerido: {campo}")

    # Construcción del Acta en formato Markdown para profesionalismo
    acta_md = f"""# ACTA DE ENTREGA DE RECTORÍA

**Número de Acta:** {data['numero_acta']}
**Fecha:** {data['fecha']}
**Lugar:** {data['lugar']}
**Institución:** {data['institucion']}

---

## INTRODUCCIÓN

Por la presente se deja constancia formal de la entrega-recepción de la Rectoría de la institución **{data['institucion']}**, ubicada en **{data.get('ubicacion_institucion', 'la dirección registrada')}**, entre las siguientes partes:

- **Rector Saliente:** {data['rector_saliente']}
- **Rector Entrante:** {data['rector_entrante']}

Ambas partes manifiestan su conformidad con el estado de los bienes y documentos que se detallan a continuación.

---

## SECCIONES DE ENTREGA

### 1. DOCUMENTOS ESCRITOS
{format_list(data['documentos_escritos'])}

### 2. DOCUMENTOS VIRTUALES
{format_list(data['documentos_virtuales'])}

### 3. SELLOS
{format_list(data['sellos'])}

### 4. CIRCUNSCRIPCIONES
{format_list(data['circunscripciones'])}

### 5. ORGANIZACIÓN INTERNA
{format_list(data['organizacion_interna'])}

### 6. DIRECCIÓN ESPIRITUAL
{data['direccion_espiritual'] if data['direccion_espiritual'] else 'No aplica.'}

### 7. ACOMPAÑAMIENTO PSICOLÓGICO
{data['acompanamiento_psicologico'] if data['acompanamiento_psicologico'] else 'No aplica.'}

### 8. FONDO ECONÓMICO
{data['fondo_economico'] if data['fondo_economico'] else 'No aplica.'}

### 9. VEHÍCULO
{data['vehiculo'] if data['vehiculo'] else 'No aplica.'}

### 10. OTROS ACTIVOS
{format_list(data['otros_activos'])}

---

## CIERRE Y FIRMAS

En constancia de lo anterior, se firma la presente acta en dos ejemplares de un mismo tenor y valor, en la ciudad de {data['lugar']}, a los {data['fecha']}.

<br><br><br>

| ______________________________ | ______________________________ |
| :--- | :--- |
| **{data['rector_saliente']}** | **{data['rector_entrante']}** |
| Rector Saliente | Rector Entrante |

<br><br><br>

| ______________________________ |
| :--- |
| **Testigo** |
"""
    return acta_md

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 generador_actas.py <archivo_datos.json>")
        sys.exit(1)
    
    json_path = sys.argv[1]
    if not os.path.exists(json_path):
        print(f"Error: El archivo {json_path} no existe.")
        sys.exit(1)
        
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        acta_md = generate_rectoria_handover(data)
        
        output_md = "acta_entrega.md"
        with open(output_md, 'w', encoding='utf-8') as f:
            f.write(acta_md)
            
        print(f"Acta generada exitosamente en: {output_md}")
        
    except Exception as e:
        print(f"Error al generar el acta: {e}")

if __name__ == "__main__":
    main()
