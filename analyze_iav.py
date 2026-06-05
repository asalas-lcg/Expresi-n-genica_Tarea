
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
        head = file.readline()
        for line in file:
            line = line.strip()
            if not line:
                continue
        