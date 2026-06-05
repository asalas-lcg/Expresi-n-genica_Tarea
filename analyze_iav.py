import sys

# se evalúa si el gen cumple con los criterios de significancia
def is_significant(exp_change, padj, exp_change_threshold = 1, padj_threshold = 0.05):
    if padj < padj_threshold and abs(exp_change) >= exp_change_threshold:
        return True

    return False

# se clasifica el gen como + o -
def classify_gen(exp_change):
    if exp_change > 0:
        return "upregulated (+)"
    else:
        return "downregulated (-)"

# se abre y lee el archivo .tsv
def load_deseq2_results(filename):
    valid_genes = []
    with open(filename, 'r') as file:
        file.readline()
        for line in file:
            line = line.strip()
            if not line:
                continue
            columnas = line.split('\t')
            if len(columnas) < 7:
                continue

            gene_name = columnas[0]
            exp_change = float(columnas[2])
            padj = float(columnas[6])

            try:
                exp_change = float(exp_change)
                padj = float(padj)
                valid_genes.append((gene_name, exp_change, padj))

            except ValueError:
                continue    

    return valid_genes

# Se filtran los genes significativos y se clasifican
def filter_genes(valid_genes, exp_change_threshold = 1, padj_threshold = 0.05):
    significant_genes = []
    for gene_name, exp_change, padj in valid_genes:
        if is_significant(exp_change, padj, exp_change_threshold, padj_threshold):
            status = classify_gen(exp_change)
            significant_genes.append((gene_name, exp_change, padj, status))
    return significant_genes

# se exportan los resultados
def results(output_filename, significant_genes):
    with open(output_filename, 'w') as file:
        file.write("Gene\tLog2FoldChange\tPadj\tStatus\n")
        for gene_name, exp_change, padj, status in significant_genes:
            file.write(f"{gene_name}\t{exp_change}\t{padj}\t{status}\n")


# se imprime el resumen a pantalla
def summary(total_valid_genes, significant_genes):
    positivos = 0
    negativos = 0
    for g in significant_genes:
        if g[3] == "upregulated (+)":
            positivos += 1
        else:
            negativos += 1
    
    print(f"Total de genes significativos: {total_valid_genes}")
    print(f"Total de genes con un cambio de expresión mayor (+): {positivos}")
    print(f"Total de genes con un cambio de expresión menor (-): {negativos}")

# función principal
def main():
    if len(sys.argv) < 3:
        print("Error")
        sys.exit(1)
        
    archivo_entrada = sys.argv[1]
    archivo_salida = sys.argv[2]
    try:
        valid_genes = load_deseq2_results(archivo_entrada)
        significant_genes = filter_genes(valid_genes)
        results(archivo_salida, significant_genes)
        summary(len(valid_genes), significant_genes)
    except FileNotFoundError:
        print("Archivo no encontrado")
        sys.exit(1)

if __name__ == "__main__":
    main()
