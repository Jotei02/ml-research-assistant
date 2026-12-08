# Routing gate: baseline

commit `no-commit+dirty` · 12 in-corpus, 12 out-of-corpus · current LOCAL_MIN_SCORE = -2.8

| Threshold | Precision | Recall | F1 | FP (answered w/o evidence) | FN (needless ArXiv) |
| --- | --- | --- | --- | --- | --- |
| -6 | 0.600 | 1.000 | 0.750 | 8 | 0 |
| -5.5 | 0.600 | 1.000 | 0.750 | 8 | 0 |
| -5.0 | 0.632 | 1.000 | 0.774 | 7 | 0 |
| -4.5 **<- best F1** | 0.632 | 1.000 | 0.774 | 7 | 0 |
| -4.0 | 0.611 | 0.917 | 0.733 | 7 | 1 |
| -3.5 | 0.667 | 0.833 | 0.741 | 5 | 2 |
| -3.0 | 0.643 | 0.750 | 0.692 | 5 | 3 |
| -2.8 **<- current** | 0.615 | 0.667 | 0.640 | 5 | 4 |
| -2.5 | 0.615 | 0.667 | 0.640 | 5 | 4 |
| -2.0 | 0.667 | 0.667 | 0.667 | 4 | 4 |
| -1.5 | 0.667 | 0.667 | 0.667 | 4 | 4 |
| -1.0 | 0.667 | 0.667 | 0.667 | 4 | 4 |
| -0.5 | 0.727 | 0.667 | 0.696 | 3 | 4 |
| 0.0 | 0.727 | 0.667 | 0.696 | 3 | 4 |
| 0.5 | 0.727 | 0.667 | 0.696 | 3 | 4 |
| 1.0 | 0.727 | 0.667 | 0.696 | 3 | 4 |
| 1.5 | 0.625 | 0.417 | 0.500 | 3 | 7 |
| 2.0 | 0.800 | 0.333 | 0.471 | 1 | 8 |
| 2.5 | 0.800 | 0.333 | 0.471 | 1 | 8 |
| 3.0 | 0.800 | 0.333 | 0.471 | 1 | 8 |
| 3.5 | 0.750 | 0.250 | 0.375 | 1 | 9 |
| 4.0 | 0.667 | 0.167 | 0.267 | 1 | 10 |
| 4.5 | 1.000 | 0.083 | 0.154 | 0 | 11 |
| 5.0 | 1.000 | 0.083 | 0.154 | 0 | 11 |
| 5.5 | 1.000 | 0.083 | 0.154 | 0 | 11 |
| 6.0 | 1.000 | 0.083 | 0.154 | 0 | 11 |

## Out-of-corpus scores (highest first; these are the false-accept risks)

- 4.15 [unrelated] how does the transformer architecture work in language models
- 1.97 [near_miss] how is pre-ejection period measured with impedance cardiography
- 1.76 [near_miss] which deep learning models estimate blood pressure from PPG alone
- -0.75 [near_miss] PPG motion artifact removal
- -2.02 [near_miss] heart rate variability features for sleep staging
- -3.73 [near_miss] how is SpO2 estimated from red and infrared PPG
- -3.98 [near_miss] ECG arrhythmia classification with CNNs
- -5.22 [near_miss] pulse wave velocity and arterial stiffness
- -7.58 [unrelated] how do I train a random forest classifier
- -9.67 [unrelated] HAR with wearable accelerometers
- -11.00 [unrelated] what is the boiling point of ethanol
- -11.09 [unrelated] what is the capital of France

Lowest in-corpus scores: -4.01, -3.56, -3.29, -2.90, 1.14
