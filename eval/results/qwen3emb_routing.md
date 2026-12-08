# Routing gate: qwen3emb

commit `0861d86+dirty` · 98 in-corpus, 25 out-of-corpus · current LOCAL_MIN_SCORE = -2.8

| Threshold | Precision | Recall | F1 | FP (answered w/o evidence) | FN (needless ArXiv) |
| --- | --- | --- | --- | --- | --- |
| -6 | 0.852 | 1.000 | 0.920 | 17 | 0 |
| -5.5 | 0.860 | 1.000 | 0.925 | 16 | 0 |
| -5.0 | 0.866 | 0.990 | 0.924 | 15 | 1 |
| -4.5 | 0.866 | 0.990 | 0.924 | 15 | 1 |
| -4.0 | 0.866 | 0.990 | 0.924 | 15 | 1 |
| -3.5 | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -3.0 | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -2.8 **<- current** | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -2.5 | 0.882 | 0.990 | 0.933 | 13 | 1 |
| -2.0 | 0.882 | 0.990 | 0.933 | 13 | 1 |
| -1.5 | 0.882 | 0.990 | 0.933 | 13 | 1 |
| -1.0 **<- best F1** | 0.882 | 0.990 | 0.933 | 13 | 1 |
| -0.5 | 0.889 | 0.980 | 0.932 | 12 | 2 |
| 0.0 | 0.894 | 0.949 | 0.921 | 11 | 5 |
| 0.5 | 0.901 | 0.929 | 0.915 | 10 | 7 |
| 1.0 | 0.908 | 0.908 | 0.908 | 9 | 9 |
| 1.5 | 0.902 | 0.847 | 0.874 | 9 | 15 |
| 2.0 | 0.909 | 0.816 | 0.860 | 8 | 18 |
| 2.5 | 0.908 | 0.704 | 0.793 | 7 | 29 |
| 3.0 | 0.900 | 0.551 | 0.684 | 6 | 44 |
| 3.5 | 0.891 | 0.418 | 0.569 | 5 | 57 |
| 4.0 | 0.865 | 0.327 | 0.474 | 5 | 66 |
| 4.5 | 0.900 | 0.276 | 0.422 | 3 | 71 |
| 5.0 | 0.882 | 0.153 | 0.261 | 2 | 83 |
| 5.5 | 0.909 | 0.102 | 0.183 | 1 | 88 |
| 6.0 | 1.000 | 0.041 | 0.078 | 0 | 94 |

## Out-of-corpus scores (highest first; these are the false-accept risks)

- 5.74 [near_miss] how is blood glucose estimated non-invasively from PPG
- 5.09 [unrelated] how does the transformer architecture work in language models
- 4.64 [near_miss] how is sleep apnea detected from ECG
- 4.35 [near_miss] what is the origin of the QRS complex in cardiac electrophysiology
- 4.08 [near_miss] which smartwatch has the most accurate heart rate sensor
- 3.22 [near_miss] EEG seizure detection with deep learning
- 2.61 [near_miss] what is the role of attention mechanisms in BCG signal processing?
- 2.14 [near_miss] can you estimate blood pressure just from BCG signals?
- 1.89 [near_miss] how is body temperature estimated from wearable sensors
- 0.71 [unrelated] HAR with wearable accelerometers
- 0.47 [near_miss] is there a relationship between PEP and BCG?
- -0.50 [near_miss] how do VLMs operate on ECG signals?
- -0.53 [near_miss] what is the difference between systolic and diastolic pressure physiologically
- -2.56 [unrelated] how do I train a random forest classifier
- -3.94 [near_miss] what is the effect of age on blood pressure?
- -5.29 [near_miss] how does surface EMG measure muscle fatigue
- -5.96 [unrelated] can the transformer beat cnn now for vision tasks now?
- -6.26 [unrelated] what is the xgboost model and what does is its principle
- -10.73 [unrelated] who is the president of the united states?
- -10.75 [unrelated] what is the largest mammal?
- -11.04 [unrelated] what is the name of that harry potter third book?
- -11.07 [unrelated] how many planets are in our solar system?
- -11.09 [unrelated] what is the capital of germany?
- -11.12 [unrelated] what is the capital of France
- -11.12 [unrelated] what is the boiling point of ethanol

Lowest in-corpus scores: -5.49, -0.85, -0.16, -0.14, -0.01
