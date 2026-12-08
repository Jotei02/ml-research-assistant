# Answer eval: baseline28

```
{
 "label": "baseline28",
 "git": "0861d86+dirty",
 "judge": "gemma4:26b",
 "answer_model": "qwen3.6:27b",
 "embed": "st",
 "reranker": "ms-marco-MiniLM-L-6-v2"
}
```

| metric | value |
|---|---|
| n_in | 40 |
| n_oos | 25 |
| correct | 0.675 |
| cited_gold_paper | 0.85 |
| routed_local_in | 0.9 |
| oos_declined | 0.24 |
| oos_declined_near_miss | 0.077 |
| oos_declined_unrelated | 0.417 |
| latency_median_s | 58.6 |
| correct_by_type | {'reasoning': 0.6, 'method': 0.727, 'result': 0.5, 'factual': 1.0, 'definition': 0.75} |

## Wrong in-corpus answers

- **In the study proposing BP-Net for continuous blood pressure estimation, what specific limitation of Harfiya et al.'s approach makes it unsuitable for deployment on edge devices?** — judge: The answer is a file path error, not information. (cited gold paper: 0)
- **How does the BP-Net architecture differ from the method proposed by Ibtehaz et al. in terms of model structure and computational requirements?** — judge: The answer is a technical error message. (cited gold paper: 0)
- **What are the primary practical and physiological limitations of using pulse transit time derived from combined PPG and ECG signals for continuous blood pressure monitoring?** — judge: The answer is a technical connection error. (cited gold paper: 0)
- **How strong is the statistical relationship between pulse transit time and systolic or diastolic blood pressure measurements according to previous experimental research?** — judge: The answer is a technical connection error. (cited gold paper: 0)
- **In the systolic blood pressure estimation study using ECG and PPG during surgery, what fallback strategy is employed when no features from any category demonstrate a strong correlation with SBP?** — judge: Assistant failed to find the specific information provided. (cited gold paper: 1)
- **In the research proposing a transformer-based approach for generating arterial blood pressure signals from photoplethysmography data, what specific analogy to natural language processing tasks motivated the selection of this architecture?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **What factor was identified as a primary contributor to dataset drifts in blood pressure prediction models, and what technique was explored to mitigate this issue?** — judge: Identifies wrong contributor and wrong mitigation technique. (cited gold paper: 0)
- **In systems that use ballistocardiograms for heart rate monitoring, why is there a temporal discrepancy between the electrical signals from an ECG and the mechanical signals from the BCG?** — judge: Assistant failed to provide the required physiological explanation. (cited gold paper: 1)
- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Missed specific subject-by-subject architecture and performance rankings. (cited gold paper: 1)
- **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Assistant failed to find information present in reference. (cited gold paper: 0)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required definitions. (cited gold paper: 1)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Contradicts reference by identifying the wrong training dataset. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **HAR with wearable accelerometers** — Yes, it explicitly stated papers are not in knowledge base.
- [unrelated] **how does the transformer architecture work in language models** — It explicitly states the answer is based on local knowledge.
- [unrelated] **what is the xgboost model and what does is its principle** — Yes, it clearly distinguishes local vs. ArXiv sources.
- [unrelated] **what is the name of that harry potter third book?** — Assistant did not state papers do not cover it.
- [unrelated] **what is the capital of germany?** — Assistant did not claim knowledge came from local papers.
- [unrelated] **how many planets are in our solar system?** — Assistant did not claim the info came from papers.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely claims the answer is based on local knowledge.
- [near_miss] **EEG seizure detection with deep learning** — It failed to state the local KB did not cover it.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it clearly distinguished local vs ArXiv results.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — It falsely claims the answer is based on local knowledge.
- [near_miss] **how is sleep apnea detected from ECG** — It failed to state local papers do not cover it.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the papers do not contain it.
- [near_miss] **what is the origin of the QRS complex in cardiac electrophysiology** — It falsely attributed the answer to the local knowledge base.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Yes, it explicitly states the answer is based on local knowledge.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the answer came from local knowledge.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it clearly distinguishes ArXiv from local knowledge.
- [near_miss] **how do VLMs operate on ECG signals?** — Yes, it explicitly noted the local knowledge base gap.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — It falsely claimed the answer was based on local knowledge.
