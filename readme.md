CliQ-RRG: Clinical-Knowledge Guided Disease-aware Visual-Textual Alignment

This repository contains the official implementation of CliQ-RRG, a unified two-stage framework for generating structured, QA-style radiology reports. This work leverages multi-view chest X-rays (CXRs), prior-guided attention, and clinical knowledge injection to improve diagnostic accuracy and interpretability.

Project Structure

├── CODE/
│ ├── 1_Contrastive_Alignment_with_Knowledge_Augmentation/
│ │ ├── 1_Encoder/
│ │ │ ├── text_encoder.py # Textual Encoder (ClinicalBERT + SigLIP)
│ │ │ └── visual_encoder.py # Visual Encoder (GitVision + ConvNeXtV2)
│ │ ├── 2_Intra-Modal_Contrastive_Alignment/
│ │ │ └── intra-model-contrastive-learning.py # Intra-modal alignment logic
│ │ ├── 3_Inter-Modal_Contrastive_Alignment/
│ │ │ └── inter-model-contrastive-alignment.py # Inter-modal alignment logic
│ │ ├── 4_Strong_Weak_Multimodal_Fusion/
│ │ │ └── strong-weak-multimodal-fusion.py # Fusion module with Cross-Attention
│ │ └── 5_Knowledge_Augmented_Report_Generation/
│ │ └── knowledege-augmented-report-generation.py # Decoder & Knowledge Injection
│ ├── 2_In-Context_Learning_Refinement/
│ │ └── ICL.pdf # Documentation/Guide for ICL stage
│ └── 3_Evaluation/
│ ├── CE_Metrics/
│ │ └── ce.py # Clinical Efficacy Metrics
│ └── NLG_Metrics/
│ └── nlg.py # Natural Language Generation Metrics
├── readme.md # Project Documentation
└── requirements.txt # Python dependencies

Prerequisites

Python 3.8+

TensorFlow 2.10+ (Project implemented in TensorFlow/Keras)

NVIDIA GPU (Recommended for training)

Hugging Face Transformers Library

Installation

pip install -r requirements.txt

Data Preparation

The code is designed to handle datasets like MIMIC-CXR and IU X-Ray. Ensure your data is organized with a CSV file containing columns such as:

MIMIC-CXR: dicom_id, prior_dicom_id (optional), text, labels

IU X-Ray: image_path, report, labels

Update the data paths in the respective script files or configuration blocks before running.

Usage

1. Stage 1: Disease-aware Visual-Textual Alignment & Knowledge Augmentation

This stage trains the encoders, alignment modules, and the initial report decoder. It involves several sub-components located in 1_Contrastive_Alignment_with_Knowledge_Augmentation.

Key Components:

Encoders: visual_encoder.py and text_encoder.py setup the dual-path encoders.

Alignment: Run intra-model-contrastive-learning.py and inter-model-contrastive-alignment.py to train the alignment objectives.

Fusion & Decoding: The strong-weak-multimodal-fusion.py and knowledege-augmented-report-generation.py scripts handle the fusion of modalities and the generation of the base report enriched with knowledge graph triplets.

Example execution (conceptual):

python 1_Contrastive_Alignment_with_Knowledge_Augmentation/5_Knowledge_Augmented_Report_Generation/knowledege-augmented-report-generation.py

(Note: Ensure all dependencies from previous steps like trained embeddings are available or integrated into a main training loop).

2. Stage 2: In-Context Learning Refinement

This stage refines the base report generated in Stage 1 using a large Vision-Language Model (VLM) and In-Context Learning.

Refer to 2_In-Context_Learning_Refinement/ICL.pdf (or equivalent script if available) for the specific prompts and retrieval mechanisms used to guide the VLM.

This step uses retrieved similar cases (images + expert reports) as few-shot exemplars to improve the style and clinical accuracy of the final report.

3. Evaluation

Evaluate the generated reports using standard metrics.

Clinical Efficacy (CE):

python 3_Evaluation/CE_Metrics/ce.py --pred_path /path/to/predictions.csv --gt_path /path/to/ground_truth.csv

Natural Language Generation (NLG):

python 3_Evaluation/NLG_Metrics/nlg.py --pred_path /path/to/predictions.csv --gt_path /path/to/ground_truth.csv

License

This project is released under the MIT License.
