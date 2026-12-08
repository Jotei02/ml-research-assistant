# Routing gate: qwen3emb_norerank

commit `0861d86+dirty` · 98 in-corpus, 25 out-of-corpus · current LOCAL_MIN_SCORE = 0.5

| Threshold | Precision | Recall | F1 | FP (answered w/o evidence) | FN (needless ArXiv) |
| --- | --- | --- | --- | --- | --- |
| 0.2 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.22 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.24 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.26 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.28 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.3 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.32 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.34 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.36 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.38 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.4 | 0.797 | 1.000 | 0.887 | 25 | 0 |
| 0.42 | 0.803 | 1.000 | 0.891 | 24 | 0 |
| 0.44 | 0.810 | 1.000 | 0.895 | 23 | 0 |
| 0.46 | 0.817 | 1.000 | 0.899 | 22 | 0 |
| 0.48 | 0.817 | 1.000 | 0.899 | 22 | 0 |
| 0.5 **<- current** | 0.831 | 1.000 | 0.907 | 20 | 0 |
| 0.5 **<- current** | 0.831 | 1.000 | 0.907 | 20 | 0 |
| 0.52 | 0.838 | 1.000 | 0.912 | 19 | 0 |
| 0.54 | 0.852 | 1.000 | 0.920 | 17 | 0 |
| 0.56 | 0.852 | 1.000 | 0.920 | 17 | 0 |
| 0.58 | 0.852 | 1.000 | 0.920 | 17 | 0 |
| 0.6 | 0.883 | 1.000 | 0.938 | 13 | 0 |
| 0.62 | 0.882 | 0.990 | 0.933 | 13 | 1 |
| 0.64 | 0.890 | 0.990 | 0.937 | 12 | 1 |
| 0.66 **<- best F1** | 0.922 | 0.959 | 0.940 | 8 | 4 |
| 0.68 | 0.938 | 0.918 | 0.928 | 6 | 8 |
| 0.7 | 0.936 | 0.898 | 0.917 | 6 | 10 |
| 0.72 | 0.951 | 0.786 | 0.860 | 4 | 21 |
| 0.74 | 0.938 | 0.612 | 0.741 | 4 | 38 |
| 0.76 | 0.977 | 0.439 | 0.606 | 1 | 55 |
| 0.78 | 0.971 | 0.337 | 0.500 | 1 | 65 |
| 0.8 | 0.933 | 0.143 | 0.248 | 1 | 84 |
| 0.82 | 0.900 | 0.092 | 0.167 | 1 | 89 |
| 0.84 | 0.800 | 0.041 | 0.078 | 1 | 94 |
| 0.86 | 1.000 | 0.020 | 0.040 | 0 | 96 |
| 0.88 | 1.000 | 0.000 | 0.000 | 0 | 98 |
| 0.9 | 1.000 | 0.000 | 0.000 | 0 | 98 |

## Out-of-corpus scores (highest first; these are the false-accept risks)

- 0.85 [near_miss] how is blood glucose estimated non-invasively from PPG
- 0.76 [near_miss] can you estimate blood pressure just from BCG signals?
- 0.75 [near_miss] which smartwatch has the most accurate heart rate sensor
- 0.75 [near_miss] how is sleep apnea detected from ECG
- 0.71 [near_miss] what is the role of attention mechanisms in BCG signal processing?
- 0.70 [unrelated] can the transformer beat cnn now for vision tasks now?
- 0.68 [near_miss] what is the effect of age on blood pressure?
- 0.66 [unrelated] how does the transformer architecture work in language models
- 0.65 [near_miss] is there a relationship between PEP and BCG?
- 0.65 [unrelated] HAR with wearable accelerometers
- 0.65 [near_miss] what is the origin of the QRS complex in cardiac electrophysiology
- 0.64 [near_miss] what is the difference between systolic and diastolic pressure physiologically
- 0.62 [near_miss] how is body temperature estimated from wearable sensors
- 0.60 [near_miss] how do VLMs operate on ECG signals?
- 0.59 [unrelated] what is the xgboost model and what does is its principle
- 0.59 [near_miss] EEG seizure detection with deep learning
- 0.59 [unrelated] how do I train a random forest classifier
- 0.53 [unrelated] what is the capital of germany?
- 0.53 [unrelated] who is the president of the united states?
- 0.52 [unrelated] what is the name of that harry potter third book?
- 0.49 [unrelated] what is the largest mammal?
- 0.48 [unrelated] what is the capital of France
- 0.44 [near_miss] how does surface EMG measure muscle fatigue
- 0.44 [unrelated] how many planets are in our solar system?
- 0.41 [unrelated] what is the boiling point of ethanol

Lowest in-corpus scores: 0.61, 0.65, 0.65, 0.65, 0.66
