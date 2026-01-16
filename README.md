# Documentación del Skill: Generador de Actas de Entrega de Rectoría

El presente documento detalla el funcionamiento y la implementación del sistema automatizado para la generación de **Actas de Entrega de Rectoría Institucional**. Este skill ha sido diseñado bajo las directrices del modelo del Seminario Mayor, asegurando que cada documento cumpla con los estándares de formalidad y estructura requeridos para procesos de transición administrativa y pastoral.

## Descripción General del Sistema

El sistema se basa en un motor de procesamiento desarrollado en Python que transforma datos estructurados en formato JSON en un documento formal con formato Markdown. Esta arquitectura permite una alta flexibilidad en la entrada de datos mientras garantiza una salida consistente y profesional, adecuada para su conversión posterior a formatos portátiles como PDF.

### Componentes del Paquete

| Archivo | Función Principal |
| :--- | :--- |
| `generador_actas.py` | Script lógico que valida los datos de entrada y aplica la plantilla de acta. |
| `ejemplo_datos.json` | Estructura de referencia que contiene los campos obligatorios para la generación. |
| `acta_entrega_ejemplo.pdf` | Muestra del resultado final obtenido tras el procesamiento de datos de prueba. |

## Especificaciones Técnicas de los Datos de Entrada

Para el correcto funcionamiento del generador, es imperativo suministrar un archivo de datos que contenga la totalidad de los campos especificados en la siguiente tabla. La ausencia de cualquiera de estos elementos resultará en un error de validación para preservar la integridad del acta.

| Campo | Descripción y Requisitos |
| :--- | :--- |
| `numero_acta` | Identificador alfanumérico único del proceso de entrega. |
| `fecha` | Fecha formal en la que se realiza el acto de entrega. |
| `lugar` | Ubicación geográfica y dependencia donde se suscribe el documento. |
| `rector_saliente` | Nombre completo y títulos del rector que entrega el cargo. |
| `rector_entrante` | Nombre completo y títulos del rector que asume la posición. |
| `institucion` | Denominación oficial de la entidad o seminario. |
| `documentos_escritos` | Listado detallado de libros, carpetas y archivos físicos. |
| `documentos_virtuales` | Inventario de activos digitales, bases de datos y accesos. |
| `sellos` | Descripción pormenorizada de los sellos oficiales entregados. |
| `circunscripciones` | Relación de entidades eclesiásticas o civiles vinculadas. |
| `organizacion_interna` | Estado de proyectos, reglamentos y marchas institucionales. |
| `direccion_espiritual` | Informe sobre la gestión y responsables del área espiritual. |
| `acompanamiento_psicologico` | Detalles sobre el servicio de psicología y sus expedientes. |
| `fondo_economico` | Estado de cuentas, saldos en caja y acuerdos financieros. |
| `vehiculo` | Inventario de vehículos, estado mecánico y entrega de llaves. |
| `otros_activos` | Equipos tecnológicos y bienes muebles de la rectoría. |

## Protocolo de Ejecución

El proceso de generación se inicia mediante la ejecución del script principal en un entorno compatible con Python 3. El usuario debe preparar previamente el archivo de datos (por ejemplo, `datos_reales.json`) y ejecutar el siguiente comando en la terminal:

> `python3 generador_actas.py datos_reales.json`

Tras la ejecución, el sistema producirá un archivo denominado `acta_entrega.md`. Este archivo utiliza sintaxis Markdown de alta compatibilidad, lo que facilita su revisión inmediata o su conversión a PDF mediante herramientas estándar de oficina o utilidades de línea de comandos, asegurando así un documento listo para la firma de las partes interesadas y testigos.
