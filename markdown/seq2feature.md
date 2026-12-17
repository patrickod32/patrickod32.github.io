# seq2feature

By [Patrick O’Donnell](https://patrickodonnell.ie/) · [Web version](https://patrickodonnell.ie/seq2feature.html)

A 5.3 MB probe predicts which sparse autoencoder features fire in Gemma 2 9B, using only text as input.

## Can we predict internal features from text?

A sparse autoencoder (SAE) reads a model’s activations. Could a small model predict the features it would find, even when you only have the text?

## Method

I trained a probe on 2,000 selected features from a GemmaScope SAE at layer 20 of Gemma 2 9B. The probe learns from the teacher’s feature scores during training. The quantized version runs on a CPU and takes just the text at inference time.

## Results

On held-out documents, **95.6% of the probe’s five highest-ranked predictions** were features that fired in the teacher. A bag-of-words baseline scored 84% on the same measure.

A second test asks whether the probe can distinguish spans where a given feature fires from spans where it stays inactive. The probe achieved a per-concept AUC of 0.90, compared with 0.75 for the bag-of-words baseline.

## Limits

The teacher can activate many features on one span. High precision among five predictions tells us little about the features the probe missed. The probe can only predict features selected for training, and the teacher itself is an imperfect measure of the concepts we care about.

[Code, trained probe and experiments](https://github.com/patrickod32/seq2feature) · [Leaderboard](https://github.com/patrickod32/seq2feature/blob/HEAD/LEADERBOARD.md)

[Technical walkthrough of seq2feature - BlueDot AI Safety project submission](https://patrickodonnell.ie/competitive-ai-safety-part-2.html)
