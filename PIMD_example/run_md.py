#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

import numpy as np
# import scipy.interpolate as spi
# import ase.io as aseio
import os

# import scipy.constants as spc


Np = 16         # number of processors

T = 500
N_tr = 15
Nbeads = 16

Potlev = 22
Pot = "../potentials/VH_%i.almtp" % (Potlev)
lmp_exe = "path_to_lmp_executable"

outdir = 'dump/'
os.system('rm -rf '+outdir)
os.mkdir(outdir)

for ib in range(Nbeads):
	if ib+1 < 10:
		os.mkdir(outdir+'/0'+str(ib+1))
	else:
		os.mkdir(outdir+'/'+str(ib+1))

a0 = 3.1
ca = 1.16


init_file = 'bcc_V2H2_octa_z.data'

os.system('cp %s lmp.data' % (init_file))

c_h = 70
n_h = int((1-c_h*0.01) * N_tr**3 * 2)

os.system(f"mpirun -np {Np} {lmp_exe} -in in.isobar -p {Nbeads}x2 -v Nst {500_000} -v Potlev {Potlev} -v Pot {Pot} -v T {T} -v Ntr {N_tr} -v outdir {outdir} -v a0 {a0} -v ca {ca} -v n_h {n_h}")
    
