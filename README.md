# Examen de Minería de Datos – FISSAL

Implementación de reglas de asociación sobre datos de atenciones oncológicas del Fondo Intangible Solidario de Salud (FISSAL), utilizando Haskell y procesamiento distribuido.

## Objetivo

Desarrollar una aplicación que permita identificar reglas de asociación entre características de pacientes oncológicos, considerando información como grupo de diagnóstico, servicio, región, sexo y rango de edad.

El proyecto contempla el procesamiento local y distribuido mediante cuatro nodos.

## Tecnologías

- Haskell
- GHC 9.4.7
- Cabal
- Control.Parallel.Strategies
- GNU Parallel
- Git y GitHub
- SSH y Tailscale para comunicación entre nodos

## Estructura del proyecto

```text
MineriaExamen/
├── Fissal.hs
├── FORMAT_4.xls
├── Formato_Metadatos_(ONCO).docx
├── Terce Examen Parcial.pdf
├── README.md
├── .gitignore
├── datasets/       # Datos originales (no versionados)
├── experimento/
│   └── evidencias-experimentales/ # Mediciones y resultados agregados
├── informe-latex/  # Borrador del informe del examen
└── salidas/        # Resultados generados (no versionados)
```

## Organización del equipo

| Integrante | Nodo | Responsabilidad |
|---|---|---|
| Ronaldo | Nodo 1 | Coordinación, escenarios A/B y pregunta 4 |
| Jose | Nodo 2 | Lectura y validación de datos, pregunta 1 |
| Kevin | Nodo 3 | Procesamiento local y paralelismo, pregunta 3 |
| Ronal | Nodo 4 | Análisis de resultados, preguntas 2 y 5 |

## Procesamiento

Se consideran dos escenarios:

### Escenario A
Cada nodo procesa su archivo local y genera sus conteos. Posteriormente, el nodo coordinador fusiona los resultados.

### Escenario B
Los registros se distribuyen por hash de identificador de paciente, procurando que todas las atenciones de un mismo paciente sean procesadas por un único nodo.

## Datos

Los archivos originales corresponden a los periodos 2019–2023.

Los CSV no se almacenan en este repositorio debido a su tamaño. Cada integrante debe disponer de los archivos que le correspondan para ejecutar las pruebas.

Las mediciones y resultados agregados de la repetición distribuida se encuentran en [`experimento/evidencias-experimentales/`](experimento/evidencias-experimentales/). Los archivos originales y las particiones CSV no se incluyen.

El borrador LaTeX del informe se encuentra en [`informe-latex/`](informe-latex/).

## Compilación

```bash
ghc -O2 -threaded -rtsopts Fissal.hs -o Fissal
```

## Estado del proyecto

- [x] Configuración inicial del repositorio.
- [x] Validación inicial de estructura de los CSV.
- [x] Configuración del entorno Haskell.
- [x] Implementación de H1–H7.
- [x] Pruebas con mano.csv.
- [x] Ejecución distribuida del escenario A.
- [x] Ejecución distribuida del escenario B.
- [x] Mediciones de rendimiento.
- [ ] Elaboración del informe final.

---

**Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)**  
Departamento Académico de Informática  
Curso: Minería de Datos  
Año: 2026
