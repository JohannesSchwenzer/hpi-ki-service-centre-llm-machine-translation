# HPI KI Service Centre – Fine-Tuning Large Language Models for Video Game Localization

## Overview

This research project investigates whether Large Language Models (LLMs) can improve machine translation quality for creative content, specifically video game localization. Traditional machine translation systems often produce literal translations that fail to capture stylistic nuances, humor, idioms, and wordplay, resulting in substantial post-editing effort by professional translators.

The project evaluates whether domain-specific fine-tuning of open-weight LLMs can bridge this gap and achieve translation quality comparable to professional human translators.

Building on the initial fine-tuning experiments, the research has been extended to specialised error correction models that identify and correct individual translation errors.

The research is conducted by **GlobaLoc GmbH** using computing infrastructure provided by the **Hasso Plattner Institute (HPI)**.

---

## Research Goals

The project focuses on four main objectives:

- Evaluate the translation capabilities of modern LLMs for English-to-German video game localization.
- Determine whether fine-tuned open-weight models can outperform commercial translation systems and proprietary LLMs.
- Develop a scalable approach for adapting translation models to new domains and language pairs.
- Develop specialised error correction models to improve translation quality and reduce post-editing effort.

---

## Background

While recent advances in machine translation have significantly improved translation accuracy, creative domains remain challenging. Video games frequently contain:

- Idioms and colloquial expressions
- Humor and puns
- Character-specific writing styles
- Context-dependent language
- Game-specific terminology

Conventional machine translation systems often translate such content literally, preserving grammatical correctness while losing intended meaning and tone.

Large Language Models have demonstrated strong zero-shot translation abilities, motivating an investigation into whether domain-specific fine-tuning can further improve performance.

---

## Dataset

Initially, the research was conducted using a large-scale professional localization corpus consisting of more than **144 million words** of parallel English-to-German translation data. The research was subsequently extended to ten additional target locales.

During this project, fine-tuning experiments were successfully scaled to:

- Up to **1 million translation segments**
- Approximately **12 million words** of training data

This represents a substantial increase over previous experiments and helped overcome earlier issues with catastrophic forgetting during fine-tuning.

The research covers eleven target locales: German, French, Spanish (Spain), Spanish (Latin America), Portuguese (Brazil), Italian, Polish, Turkish, Russian, Arabic, and Japanese.

---

## Methodology

The study evaluated:

- ChatGPT-4
- ChatGPT-5 Mini
- Base Gemma 3 27B IT
- Multiple fine-tuned Gemma 3 27B IT variants
- Gemma 4 12B, 26B-A4B, and E4B models

The base Gemma models were fine-tuned using Low-Rank Adaptation (LoRA) on progressively larger datasets ranging from 5,000 to 1,000,000 translation segments.

Models were evaluated on professionally curated test sets containing stylistically challenging text, puns, and creative language.

Translation quality was assessed using three evaluation metrics:

- **BLEU:** Measures overlap between generated and reference translations.
- **chrF:** Measures character-level similarity between translations.
- **TER:** Measures the editing operations required to match the reference translation.

Higher BLEU and chrF scores indicate better performance, while lower TER scores indicate fewer edits required to match the reference.

Additionally, translations were reviewed by professional in-house translators.

---

## Key Findings

### German Datasets: Technical Documentation and In-Game Translation Strings

#### German Test Set A

| Model | BLEU ↑ | chrF ↑ | TER ↓ |
|---|---:|---:|---:|
| Gemma 3 27B | 73.46 | 76.15 | 43.20 |
| Fine-Tuning 5k | 76.71 | 79.58 | 37.08 |
| Fine-Tuning 50k | 80.51 | 82.93 | 28.40 |
| Fine-Tuning 100k | 79.31 | 82.33 | 29.98 |
| Fine-Tuning 500k | 82.64 | 84.86 | 24.06 |
| Fine-Tuning 1M | **83.41** | **86.91** | **23.67** |
| ChatGPT-4 | 71.85 | 75.12 | 47.14 |
| ChatGPT-5 Mini | 72.39 | 73.02 | 45.76 |

#### German Test Set B

| Model | BLEU ↑ | chrF ↑ | TER ↓ |
|---|---:|---:|---:|
| Gemma 3 27B | 78.59 | 77.50 | 44.13 |
| Fine-Tuning 5k | 82.90 | 83.59 | 31.01 |
| Fine-Tuning 50k | 82.84 | 83.74 | 30.17 |
| Fine-Tuning 100k | 84.53 | 85.49 | 25.14 |
| Fine-Tuning 500k | 86.42 | 87.77 | 24.30 |
| Fine-Tuning 1M | **87.93** | **89.10** | **20.95** |
| ChatGPT-4 | 79.09 | 77.08 | 41.34 |
| ChatGPT-5 Mini | 78.69 | 75.69 | 44.97 |

**Training Data:** The number following each fine-tuning model indicates the number of translation segments used during training (e.g., 5k = 5,000 segments, 100k = 100,000 segments, 1M = 1,000,000 segments).

#### Fine-Tuning Substantially Improves Translation Quality

Fine-tuned models consistently outperformed their base counterparts across all three evaluation metrics on both German test sets.

The best-performing model achieved the following improvements compared with the base model:

| Metric | Test Set A | Test Set B |
|---|---:|---:|
| BLEU improvement | +9.95 | +9.34 |
| chrF improvement | +10.76 | +11.60 |
| TER reduction | 19.53 | 23.18 |
| Relative TER reduction | 45.2% | 52.5% |

#### More Training Data Led to Better Results

Translation quality generally improved as the size of the fine-tuning dataset increased. The best-performing model across all three evaluation metrics was trained on the largest dataset evaluated, containing one million translation segments.

#### Open-Weight Models Can Compete with Commercial Systems

After domain-specific fine-tuning, the Gemma 3 model surpassed:

- ChatGPT-4
- ChatGPT-5 Mini
- DeepL

The fine-tuned model outperformed both ChatGPT models across all three metrics on both German test sets. The project also reported improvements over DeepL on benchmarks where both systems were evaluated.

#### Near-Human Translation Quality

Professional in-house translators qualitatively rated the best-performing model's output as **near human quality**.

---

### Extension to Ten Additional Languages and More Challenging Domains

We extended the research to **ten additional target locales** and evaluated domain-specific fine-tuning on more challenging translation tasks, including user-interface localization.

The corresponding LoRA model weights are available through the [repository releases](https://github.com/JohannesSchwenzer/hpi-ki-service-centre-llm-machine-translation/releases).

#### German

| Dataset Size | Model | BLEU ↑ | chrF ↑ | TER ↓ |
|---:|---|---:|---:|---:|
| 50 | Gemma 3 27B | 40.35 | 64.51 | 52.89 |
| 50 | Fine-Tuned | **52.06** | **74.81** | **40.65** |
| 50 | Fine-Tuned v2 | 51.87 | 74.34 | 40.88 |
| 100 | Gemma 3 27B | 44.32 | 62.79 | 58.83 |
| 100 | Fine-Tuned | 51.86 | **71.75** | **46.76** |
| 100 | Fine-Tuned v2 | **52.34** | 71.70 | 46.89 |

#### Spanish (Spain)

| Dataset Size | Evaluation Set | Model | BLEU ↑ | chrF ↑ | TER ↓ |
|---:|---|---|---:|---:|---:|
| 50 | In-training | Fine-Tuned | 61.96 | 77.12 | 30.90 |
| 50 | Out-of-training | Gemma 3 27B | 50.40 | 68.41 | 36.40 |
| 50 | Out-of-training | Fine-Tuned | **63.45** | **77.80** | **27.55** |
| 100 | In-training | Fine-Tuned | 57.53 | 75.77 | 35.08 |
| 100 | Out-of-training | Fine-Tuned | **67.84** | **82.42** | **26.12** |

#### French

| Dataset Size | Evaluation Set | Model | BLEU ↑ | chrF ↑ | TER ↓ |
|---:|---|---|---:|---:|---:|
| 50 | In-training | Gemma 3 27B | 60.07 | 73.58 | 40.13 |
| 50 | In-training | Fine-Tuned | **76.11** | **87.87** | **22.20** |
| 50 | Out-of-training | Gemma 3 27B | 45.85 | 68.42 | 44.77 |
| 50 | Out-of-training | Fine-Tuned | **53.79** | **74.20** | **36.25** |
| 100 | In-training | Gemma 3 27B | 46.82 | 70.07 | 44.50 |
| 100 | In-training | Fine-Tuned | **62.42** | **79.00** | **30.30** |
| 100 | Out-of-training | Gemma 3 27B | 44.06 | 66.02 | 46.77 |
| 100 | Out-of-training | Fine-Tuned | **54.41** | **74.29** | **35.14** |

#### Portuguese (Brazil)

| Dataset Size | Evaluation Set | Model | BLEU ↑ | chrF ↑ | TER ↓ |
|---:|---|---|---:|---:|---:|
| 50 | In-training | Fine-Tuned | 69.31 | 83.70 | 20.22 |
| 50 | Out-of-training | Fine-Tuned | 63.35 | 78.89 | 29.02 |
| 100 | In-training | Fine-Tuned | 59.12 | 76.84 | 27.92 |
| 100 | Out-of-training | Fine-Tuned | 55.82 | 73.66 | 35.77 |

The results demonstrate that domain-specific fine-tuning can also improve translation quality beyond English-to-German translation. In particular, improvements on out-of-training French and Spanish datasets indicate that the models can generalize to previously unseen translation segments.

---

## Specialised Error Correction

### German Article Correction Using GBERT

Despite the substantial improvements achieved through domain-specific fine-tuning, machine translations continue to contain grammatical errors that require manual post-editing.

As a first step towards a modular translation and quality assurance architecture, we developed two specialised German BERT models (GBERT D and GBERT E) to identify and correct grammatical article errors.

The models address errors involving grammatical gender, case, and article selection. The objective is to correct individual errors without unnecessarily modifying parts of a translation that are already correct.

We compared two different model architectures:

- Specialised encoder-based GBERT models
- Generative Gemma 4B models fine-tuned for article correction

Precision was prioritised over recall, as introducing new errors into otherwise correct translations is particularly undesirable in a professional localization workflow. The F₀.₅ score was therefore selected as the primary evaluation metric.

### Article Correction Results

The following table summarises the results on the synthetic domain-specific benchmark.

| Model | Precision ↑ | Recall ↑ | F₀.₅ ↑ | False Correction Rate ↓ |
|---|---:|---:|---:|---:|
| GBERT D | 98.99% | 95.71% | 98.31% | 0.36% |
| GBERT E | 98.76% | **96.09%** | 98.22% | 0.51% |
| GBERT D/E Agreement | **99.39%** | 94.38% | **98.34%** | **0.24%** |
| Gemma G1 Full Domain | 98.69% | 92.39% | 97.36% | 0.51% |
| Gemma G1 Mixed | 97.35% | 92.52% | 96.35% | 0.91% |

#### Specialised GBERT Models Outperform Larger Generative Models

Both individual GBERT models outperformed the fine-tuned Gemma configurations across all four evaluation metrics.

These results demonstrate that larger generative language models do not necessarily provide an advantage for narrowly defined grammatical correction tasks.

#### Model Agreement Improves Correction Reliability

The strongest F₀.₅ score was achieved by combining the predictions of GBERT D and GBERT E. Corrections are only accepted when both models propose the same correction.

This approach achieved:

- **99.39% precision**
- **94.38% recall**
- **98.34% F₀.₅ score**
- **0.24% false correction rate**

Compared with the individual GBERT D and E models, the agreement mechanism reduced the false correction rate by approximately 33% and 53%, respectively.

### LLM-Based Verification

To further improve correction reliability, we investigated whether a generative language model could verify the corrections proposed by GBERT within their linguistic context.

Two verification approaches were evaluated: a pretrained Gemma 4B model and a Gemma 4B model specifically fine-tuned for article correction.

An initial manual evaluation on localization data yielded the following results:

| Metric | GBERT Agreement | + Pretrained Gemma | + Fine-Tuned Gemma |
|---|---:|---:|---:|
| Genuine Corrections Retained | 8/8 | **8/8** | 5/8 |
| Harmful Corrections Prevented | 0/12 | **12/12** | **12/12** |
| Genuine Corrections Lost | 0 | **0** | 3 |

Both verification models successfully rejected all 12 occurrences of an incorrect correction involving a character name. However, the fine-tuned verifier also rejected three genuine corrections, whereas the pretrained model retained all eight.

These preliminary results suggest that a pretrained LLM can complement specialised encoder-based models by evaluating proposed corrections within their broader linguistic context.

Further evaluation on larger production datasets is required to establish the reliability of this approach.

### Proposed Error Correction Architecture

The preferred architecture combines three models:

1. **GBERT D:** Identifies potential article errors and proposes corrections.
2. **GBERT E:** Independently evaluates the same text and confirms proposed corrections.
3. **Pretrained Gemma 4B:** Verifies agreed corrections within their linguistic context.

Only corrections that pass both the agreement and verification stages are applied.

This modular approach combines the precision and computational efficiency of specialised encoder-based models with the contextual reasoning capabilities of generative LLMs.

---

## Model Weights and Inference

### Gemma 3 Translation Models

The fine-tuned LoRA adapters are available through the following repository releases:

| Model | Download |
|---|---|
| Gemma 3 27B IT – 5k segments | [LoRA weights](https://github.com/JohannesSchwenzer/hpi-ki-service-centre-llm-machine-translation/releases/tag/finetune-v3-5k) |
| Gemma 3 27B IT – 1M segments | [LoRA weights](https://github.com/JohannesSchwenzer/hpi-ki-service-centre-llm-machine-translation/releases/tag/finetune-v3-1Mio) |
| Multilingual UI localization | [LoRA weights](https://github.com/JohannesSchwenzer/hpi-ki-service-centre-llm-machine-translation/releases/tag/multilingual-ui-lora-weights) |

### GBERT Article Correction Models

Both specialised German article correction models have been added to the [repository releases](https://github.com/JohannesSchwenzer/hpi-ki-service-centre-llm-machine-translation/releases).

| Model | Precision ↑ | Recall ↑ | F₀.₅ ↑ | Download |
|---|---:|---:|---:|---|
| GBERT D | 98.99% | 95.71% | 98.31% | [Model weights](../../releases/tag/gbert-article-correction-d-v1.0) |
| GBERT E | 98.76% | 96.09% | 98.22% | [Model weights](../../releases/tag/gbert-article-correction-e-v1.0) |
| GBERT D/E Agreement | **99.39%** | 94.38% | **98.34%** | Requires both models |

The models can be used independently or combined through the agreement mechanism described above.

For professional localization workflows, we recommend evaluating the combined GBERT D/E approach with pretrained Gemma verification.

### Running Inference with the Gemma 3 Translation Models

#### Requirements

- Python 3.12
- Access to [google/gemma-3-27b-it](https://huggingface.co/google/gemma-3-27b-it) on Hugging Face
- Sufficient GPU or system memory to load the base model and merge the LoRA adapter

The base model requires approximately 54 GB of memory for its BF16 weights alone. Additional memory is required for merging and inference.

#### Installation

Clone the repository:

```bash
git clone https://github.com/JohannesSchwenzer/hpi-ki-service-centre-llm-machine-translation.git
cd hpi-ki-service-centre-llm-machine-translation
```

Install the dependencies:

```bash
python -m pip install torch==2.9.0 torchvision==0.24.0 transformers==4.57.1 peft==0.18.1 accelerate sentencepiece
```

Authenticate with Hugging Face:

```bash
hf auth login
```

#### Run Inference

The example script [`examples/translate.py`](examples/translate.py) loads Gemma 3 27B IT, merges the LoRA adapter into the base model, and translates an English game string into German.

1. Download and extract the desired LoRA adapter.
2. Set `lora_path` in the example script to the extracted adapter directory.
3. Ensure that the directory contains both `adapter_config.json` and `adapter_model.safetensors` (or `adapter_model.bin`).
4. Run the example script:

```bash
python examples/translate.py
```

To translate another string, modify the `text` variable. For another target language, adjust the translation prompt and select the corresponding multilingual adapter.

The example demonstrates model inference. Reproducing the benchmark scores requires the original evaluation configuration.

---

## Future Research

Planned future work includes:

- Expanding evaluation to 12 language pairs
- Testing additional video game franchises
- Evaluating newer open-weight models
- Further improving translation quality through larger fine-tuning datasets
- Developing specialised error correction models for additional grammatical and semantic error categories
- Automatic detection and classification of translation errors
- Integration of translation memories and CAT algorithms into LLM-based translation workflows
- Development of a modular translation architecture combining fine-tuned LLMs, specialised error correction models, and automatic quality assurance

The overarching objective is to move beyond individual fine-tuned translation models towards an adaptive, knowledge-augmented translation system capable of achieving consistently high translation quality under real production conditions.

---

## Acknowledgements

This project was funded by the German Federal Ministry of Research, Technology and Space through the **KI-Servicezentrum Berlin-Brandenburg** initiative (Funding Code: 16IS22092).

The responsibility for the content of the research lies with the authors.