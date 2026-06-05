En este documento se busca describir el problema y los requisitos del programa.


# Contexto del proyecto

## Problema
Se desea analizar un archivo de resultados de DESeq2 para identificar genes diferencialmente expresados durante una infección por Influenza A Virus.
La identificación de genes diferencialmente expresados será basada en dos principios:
    - Un cambio notable (>=1) en la expresión del gen
    - Un padj (<0.05) que nos pueda dar confianza sobre los valores de la expresión

## Objetivo del programa
Construir una primera versión de un programa en Python que lea un archivo TSV, filtre genes significativos y clasifique genes sobreexpresados y subexpresados.


    Tomaremos como archivo de entrada a:
        data/iav_deseq2_results.tsv

    Generaremos un archivo de salida:
        results/iav_significant_genes.tsv


## Ejemplo de salida esperada

```text
gene    log2FoldChange    padj    status
MX1    4.2    0.0001    upregulated
IFIT1    5.1    0.00001    upregulated
```

En esta primera versión se trabajará únicamente con la información del archivo DESeq2.
En versiones posteriores se explorará cómo integrar información adicional de genes usando archivos GFF.


## Requisitos funcionales

1) El programa será capaz de leer un archivo .tsv (DESeq2)
2) El programa será capaz de extraer el nombre del gen, log2FoldChange y padj
3) El programa será capaz de ignorar líneas vacias, inválidas o incompletas sin arrojar error a pantalla
4) El programa será capaz de identificar genes significativos tomando como referentes los dos principios
5) Una vez pasado el filtro de identificación de genes significativos, el programa podrá clasificar genes como sobreexpresados o subexpresados
6) El programa imprimirá a pantalla un resumen 
7) El programa será capaz de exportar los genes significativos en un formato de 4 columnas:
    nombre del gen, log2FoldChange, padj, +/-

## Criterios de significancia
Un gen se considerará diferencialmente expresado si cumple:
    - padj < 0.05
    - abs(log2FoldChange) >= 1

Si log2FoldChange > 0, el gen se clasificará como sobreexpresado (+)
Si log2FoldChange < 0, el gen se clasificará como subexpresado (-)