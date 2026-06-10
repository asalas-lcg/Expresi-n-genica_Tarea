# Analizador de expreión diferencial génica

El proyecto está diseñado para analizar un archivo .tsv para dar un resultado de genes segnificativos y diferencia en expresión. 

## Estructura del proyecto
```text
iav_deseq2_analysis/
├── data/
│   ├── iav_deseq2_results.tsv       # Archivo de entrada con datos crudos de DESeq2
│   └── human_genes.gff              # Archivo de anotación genómica (opcional)
├── results/
│   └── iav_significant_genes.tsv    # Tabla de salida filtrada con 4 columnas
├── docs/
│   ├── context.md                   # Requisitos funcionales y contexto biológico
│   ├── design.md                    # Arquitectura de funciones y diagrama lógico
│   └── test_cases.md                # Escenarios de prueba y control de límites
└── analyze_iav.py                   # Script principal de ejecución


## Filtros

Se utilizaron dos principios para considerar si un gen es significativo:
    - padj <0.05
    - exp_change >= 1

Una vez filtrados los genes, se utillizó una clasificación para determinar si el cambio de expresión es + o -
    - exp > 0   El gen es sobreexpresado
    - exp_change < 0    El gen es subexpresado

## Casos límites

Se tomaron los casos límites expuestos en el documento como guía

## Reporte
Se espera un reporte de análisis empreso en la pantalla + un archivo de resultados con las columnas utilizadas y la clasificación de genes (+/-).