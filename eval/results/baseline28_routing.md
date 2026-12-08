# Routing gate: baseline28

commit `0861d86+dirty` · 98 in-corpus, 25 out-of-corpus · current LOCAL_MIN_SCORE = -2.8

| Threshold | Precision | Recall | F1 | FP (answered w/o evidence) | FN (needless ArXiv) |
| --- | --- | --- | --- | --- | --- |
| -6 | 0.860 | 1.000 | 0.925 | 16 | 0 |
| -5.5 | 0.866 | 0.990 | 0.924 | 15 | 1 |
| -5.0 | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -4.5 | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -4.0 | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -3.5 **<- best F1** | 0.874 | 0.990 | 0.928 | 14 | 1 |
| -3.0 | 0.873 | 0.980 | 0.923 | 14 | 2 |
| -2.8 **<- current** | 0.873 | 0.980 | 0.923 | 14 | 2 |
| -2.5 | 0.873 | 0.980 | 0.923 | 14 | 2 |
| -2.0 | 0.872 | 0.969 | 0.918 | 14 | 3 |
| -1.5 | 0.880 | 0.969 | 0.922 | 13 | 3 |
| -1.0 | 0.895 | 0.959 | 0.926 | 11 | 4 |
| -0.5 | 0.911 | 0.939 | 0.925 | 9 | 6 |
| 0.0 | 0.909 | 0.918 | 0.914 | 9 | 8 |
| 0.5 | 0.908 | 0.908 | 0.908 | 9 | 9 |
| 1.0 | 0.902 | 0.847 | 0.874 | 9 | 15 |
| 1.5 | 0.895 | 0.786 | 0.837 | 9 | 21 |
| 2.0 | 0.914 | 0.755 | 0.827 | 7 | 24 |
| 2.5 | 0.901 | 0.653 | 0.757 | 7 | 34 |
| 3.0 | 0.911 | 0.520 | 0.662 | 5 | 47 |
| 3.5 | 0.884 | 0.388 | 0.539 | 5 | 60 |
| 4.0 | 0.861 | 0.316 | 0.463 | 5 | 67 |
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
- 2.61 [near_miss] can you estimate blood pressure just from BCG signals?
- 2.61 [near_miss] what is the role of attention mechanisms in BCG signal processing?
- 1.92 [near_miss] EEG seizure detection with deep learning
- 1.89 [near_miss] how is body temperature estimated from wearable sensors
- -0.63 [near_miss] is there a relationship between PEP and BCG?
- -0.65 [near_miss] what is the effect of age on blood pressure?
- -1.23 [near_miss] what is the difference between systolic and diastolic pressure physiologically
- -1.45 [near_miss] how do VLMs operate on ECG signals?
- -1.82 [unrelated] HAR with wearable accelerometers
- -5.29 [near_miss] how does surface EMG measure muscle fatigue
- -5.96 [unrelated] can the transformer beat cnn now for vision tasks now?
- -6.14 [unrelated] how do I train a random forest classifier
- -6.26 [unrelated] what is the xgboost model and what does is its principle
- -7.99 [unrelated] what is the name of that harry potter third book?
- -8.75 [unrelated] how many planets are in our solar system?
- -10.65 [unrelated] what is the largest mammal?
- -10.89 [unrelated] who is the president of the united states?
- -11.00 [unrelated] what is the capital of germany?
- -11.07 [unrelated] what is the capital of France
- -11.08 [unrelated] what is the boiling point of ethanol

Lowest in-corpus scores: -5.69, -3.32, -2.36, -1.21, -0.85
