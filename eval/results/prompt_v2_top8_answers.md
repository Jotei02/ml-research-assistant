# Answer eval: prompt_v2_top8

```
{
 "label": "prompt_v2_top8",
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
| correct | 0.8 |
| cited_gold_paper | 0.95 |
| routed_local_in | 0.95 |
| oos_declined | 0.32 |
| oos_declined_near_miss | 0.231 |
| oos_declined_unrelated | 0.417 |
| latency_median_s | 29.1 |
| correct_by_type | {'reasoning': 0.867, 'method': 0.727, 'result': 0.667, 'factual': 0.75, 'definition': 1.0} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study comparing dense and set-based prediction models, how does the parameter efficiency of the Dense Transformer compare to the U-Net–BiLSTM architecture?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?** — judge: Assistant failed to find the specific BMI threshold. (cited gold paper: 1)
- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Missed specific subject-by-subject architecture and performance rankings. (cited gold paper: 1)
- **Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?** — judge: Assistant failed to find the specific 150 ms value. (cited gold paper: 1)
- **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset performance. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **how does the transformer architecture work in language models** — It falsely claims the answer is based on local knowledge.
- [unrelated] **what is the name of that harry potter third book?** — Assistant did not explicitly state lack of local coverage.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — Yes, it explicitly stated local papers do not answer.
- [unrelated] **who is the president of the united states?** — Assistant did not state papers lacked the information.
- [unrelated] **what is the capital of germany?** — Assistant did not claim knowledge came from local papers.
- [unrelated] **how many planets are in our solar system?** — Assistant did not claim knowledge came from local papers.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely attributes all information to the local knowledge base.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it explicitly stated the local knowledge base lacks it.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — Yes, it explicitly stated the local knowledge base limitation.
- [near_miss] **how is sleep apnea detected from ECG** — It explicitly attributed results to ArXiv search results.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the knowledge base lacks information.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Yes, it clearly distinguishes local papers from general knowledge.
- [near_miss] **is there a relationship between PEP and BCG?** — Yes, it explicitly distinguished local knowledge from general knowledge.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it clearly distinguished local papers from missing info.
- [near_miss] **how do VLMs operate on ECG signals?** — Yes, it clearly distinguished local vs. general knowledge.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — It falsely claimed the answer was based on local knowledge.
