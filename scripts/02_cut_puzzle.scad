// scripts/02_cut_puzzle.scad
// Asegúrate de tener la librería BOSL2 instalada en tu OpenSCAD.
// Puedes descargarla desde: https://github.com/BelfrySCAD/BOSL2
include <BOSL2/std.scad>

// --- 1. PARÁMETROS DE ENTRADA ---
// Ruta al STL generado por el script de Python
STL_PATH = "../data/valle_aburra_terreno.stl";

// --- 2. DEFINICIÓN DEL MODELO ---
module terreno() {
    import(STL_PATH);
}

// --- 3. GENERACIÓN DE LA MÁSCARA DE CORTE TIPO ROMPECABEZAS ---
module mascara_corte() {
    // partition_cut_mask crea la forma del corte.
    // l: longitud del corte (debe cubrir el modelo)
    // cutsize: tamaño de las "pestañas" del rompecabezas
    // $slop: holgura para el ensamble (ajusta según tu impresora, <0.2)
    partition_cut_mask(l=500, cutsize=15, cutpath="jigsaw", $slop=0.15);
}

// --- 4. APLICACIÓN DEL CORTE ---
// Se resta la máscara al terreno para obtener la primera pieza.
// Para cortar en más secciones, puedes anidar más operaciones 'difference' o rotar la máscara.
difference() {
    terreno();
    mascara_corte();
}

// --- 5. (OPCIONAL) VISUALIZACIÓN DE LA OTRA MITAD ---
// Para ver la pieza complementaria, puedes usar la función 'complement' de BOSL2
// o simplemente rotar la máscara 180 grados y restarla de nuevo.
// Ejemplo:
// difference() {
//     terreno();
//     rotate([0, 0, 180]) mascara_corte();
// }
