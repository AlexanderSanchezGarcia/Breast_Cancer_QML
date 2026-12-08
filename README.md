# Variational Quantum Transform Model for a Hybrid Breast Cancer Pre-diagnosis System

**Terminal Work No. 2026-B039**  
Bachelor of Science in Data Science — ESCOM, National Polytechnic Institute

**Student:** Sánchez García Miguel Alexander

---

## Description

This project explores the use of variational quantum transforms (VQT) implemented
in Qiskit as a feature encoding mechanism for characteristics extracted from digital mammograms,
integrating these quantum representations as input to a classical neural network (PyTorch)
for binary classification of breast cancer (benign / malignant).

The dataset used is **CBIS-DDSM** (Curated Breast Imaging Subset of Digital Database
for Screening Mammography), publicly available at The Cancer Imaging Archive (TCIA).

> ⚠️ This project is an academic research prototype.
> It does not constitute a certified medical diagnostic device.

**Defended in November 2026 (grade 10/10).** Full report: [Docs/Technical_Report.pdf](Docs/Technical_Report.pdf) (in Spanish).

---

## Key findings

This is a **feasibility study**: the goal was to measure whether quantum embeddings make the
classes more separable and to document the simulator's limits, not to beat classical models.

- **No quantum advantage on these data.** No quantum embedding improved class separability
  over the classical baselines (kernel-target alignment, geometric difference, Davies-Bouldin,
  Fisher); the classical RBF kernel stayed ahead in all 20 subsamples. The same MLP scored
  0.07–0.14 lower test AUC on the quantum features, and no quantum model was significantly ahead.
- **The quantum kernel is concentrated.** Its median off-diagonal value is ~0.003, against 0.61
  for the RBF kernel; with 1,024 shots, 16–74 % of the kernel entries would read exactly 0.
- **The loss is in the readout, not the encoding.** A quantum-kernel SVM on the same circuit matches
  the classical SVM and beats the MLP on ⟨Z⟩ expectation values by 0.10–0.13 AUC.
- **The absence of advantage belongs to these labels.** On labels constructed to favor the quantum
  geometry, the projected quantum kernel reaches 0.99 AUC against 0.80–0.82 for classical kernels.

![Kernel concentration](Docs/Figures/M5_kernel_concentration.png)

---

## Repository Structure

```
TT/
├── Code/
│   ├── 1_EDA.ipynb                        # Module 1: data loading and exploratory analysis
│   ├── 2_Preprocessing.ipynb              # Module 2: aligned (image, mask) pairs for PyRadiomics
│   ├── 3_Feature_Extraction.ipynb         # Module 3: radiomic features (PyRadiomics)
│   ├── 4_Selection_and_Scaling.ipynb      # Module 4: feature selection, angular scaling, CV folds
│   ├── 5a_Embeddings.ipynb                # Module 5: the five conditions C1–C5
│   ├── 5b_Quantum_Kernels.ipynb           # Module 5: fidelity kernels and bandwidth sweep
│   ├── 6_Separability.ipynb               # Module 6: kernel and embedding separability (OE-3)
│   ├── 7_Classification.ipynb             # Module 7: same MLP on C1–C5, CV + test, sensitivity analyses
│   ├── 8_Comparison.ipynb                 # Module 8: Spearman M6–M7, masses vs calcifications, OE-6
│   ├── benchmark/                             # Simulator studies behind the design decisions
│   │   ├── B1_Quantum_Benchmark.ipynb         # Resource benchmark of the quantum circuit
│   │   ├── B2_Design_Verifications.ipynb      # Checks behind the circuit design decisions
│   │   └── B3_Sampling_and_Concentration.ipynb # Shot-noise study and embedding concentration
│   ├── experiments/                           # Exploratory analyses that do not change the design
│   │   ├── X1_Selection_Information_Loss.ipynb # Information lost when keeping 12 of 67 features
│   │   ├── X2_Kernel_Class_Structure.ipynb     # Similarity within and between classes in each kernel
│   │   ├── X3_Fewer_Qubits_k8.ipynb            # Modules 4–6 repeated with 8 qubits (robustness, Q-013)
│   │   ├── X4_QSVM_and_67_Features.ipynb       # Quantum kernel SVM against the readout, and the 67 features
│   │   ├── X5_Pipeline_Audit.ipynb             # Independent audit of labels, leakage, kernel and encoding
│   │   ├── X6_Searching_for_Advantage.ipynb    # Nested search over quantum and classical kernels, Appendix G
│   │   ├── X7_Theta_Draws.ipynb                # Ten draws of the ansatz parameters theta (H-053)
│   │   ├── X8_Trained_Theta.ipynb              # Theta trained with the MLP; parameter shift vs autodiff (H-054)
│   │   └── X9_Sample_Size.ipynb                # Separability with 20 subsamples of 200 and the full train set (H-055)
│   ├── env/                     # Reproducible environment definitions
│   ├── results/                 # CSV results and audits of every notebook
│   └── tools/                   # Number traceability against the CSVs, LaTeX tables from the CSVs
├── Data/                        # CBIS-DDSM CSV metadata, DICOM images and processed/ outputs (not versioned)
├── Docs/
│   ├── Figures/
│   ├── Logos/
│   ├── capitulos/               # Report chapters, one file per subsection (\input into Technical_Report.tex)
│   ├── codigo/                  # Code listings for the appendices, extracted from the notebooks
│   ├── insumos/                 # Reading notes (fichas), extra preamble, bibitems and audit reports
│   ├── tablas/                  # LaTeX tables generated by Code/tools/tablas_latex.py
│   ├── Technical_Report.bib
│   ├── Technical_Report.pdf
│   └── Technical_Report.tex
├── Other/
│   ├── bitacora_decisiones.md        # Decision log (D-xxx), findings (H-xxx) and questions (Q-xxx)
│   ├── plan_trabajo.html
│   ├── ESCOM/                        # CATT formats and procedures (the signed protocol is not versioned)
│   ├── verificacion/                 # Verified corrections, number traceability, references to review
│   └── archivo/                      # Superseded material kept for the record (see Other/README.md)
├── .gitignore
└── README.md
```

---

## Dataset

Mammographic images **are not included** in this repository due to their size (163 GB)
and TCIA usage terms. The `Data/` directory is excluded from version control; it contains
the CBIS-DDSM metadata CSV files and locally obtained DICOM images.

To reproduce the experiments:

1. Create a free account at [The Cancer Imaging Archive](https://www.cancerimagingarchive.net).
2. Download the [NBIA Data Retriever](https://wiki.cancerimagingarchive.net/display/NBIA/Downloading+TCIA+Images).
3. Obtain the CBIS-DDSM images through TCIA and place the downloaded data in `Data/`.

**Mandatory dataset citation (CC BY 3.0 license):**
> Sawyer-Lee, R., Gimenez, F., Hoogi, A., & Rubin, D. (2016).
> Curated Breast Imaging Subset of Digital Database for Screening Mammography (CBIS-DDSM).
> The Cancer Imaging Archive. https://doi.org/10.7937/K9/TCIA.2016.7O02S9CY

---

## Environments

Environment definitions and reproduction notes are available in
[Code/env/README.md](Code/env/README.md).

---

## Documentation and Project Records

The technical report source, bibliography, compiled PDF, figures, and institutional logos
are located in `Docs/`. Academic records, the work plan, decision log, and benchmark
findings are located in `Other/`.

---

## Contact

**Student:** Sánchez García Miguel Alexander — msanchezg1904@alumno.ipn.mx  
**Institution:** Superior School of Computing (ESCOM) — IPN, Mexico
