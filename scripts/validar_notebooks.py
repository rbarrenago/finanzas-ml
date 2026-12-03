"""Ejecuta los notebooks en memoria, sin red ni modificación de sus archivos."""
import os
from pathlib import Path
import nbformat
from nbclient import NotebookClient

os.environ.setdefault('OMP_NUM_THREADS','1')
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('MPLBACKEND','Agg')
ROOT=Path(__file__).resolve().parents[1]
paths=[ROOT/'notebooks/inversion_y_machine_learning.ipynb',*sorted((ROOT/'notebooks/profesional').glob('*.ipynb'))]
for path in paths:
    nb=nbformat.read(path,as_version=4)
    if path.name=='inversion_y_machine_learning.ipynb':
        found=False
        for cell in nb.cells:
            if cell.cell_type=='code' and 'FORZAR_SINTETICOS = False' in cell.source:
                cell.source=cell.source.replace('FORZAR_SINTETICOS = False','FORZAR_SINTETICOS = True')
                found=True
        if not found: raise ValueError('No se puede activar modo sintético en el notebook del aula')
    nbformat.validate(nb)
    print('Ejecutando',path.relative_to(ROOT),flush=True)
    NotebookClient(nb,timeout=240,kernel_name='python3',resources={'metadata':{'path':str(ROOT)}}).execute()
    print('OK',flush=True)
