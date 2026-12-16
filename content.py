summaries = {
'y-combinator-for-ai-safety': 'Could a startup accelerator model help AI safety funders find promising teams? I propose open applications, small seed grants and a shared review process.',
'swarm-attacks-and-the-colluders-dilemma': 'Recruiting more agents can make collusion more effective and easier to detect. I propose testing whether copies of agents can report what they witnessed.',
'competitive-ai-safety': 'How could competitions advance AI safety? I test this idea by training a 5.3 MB probe to predict sparse autoencoder features from text.',
'measuring-impact-landed-writes': 'How much does a neuron contribute after RMSNorm? Landed Writes tracks how normalization changes the scale of each contribution to the residual stream.',
'the-end-of-the-digital-age': 'Computing began with people designing logical circuits. What would it take to read the circuits that neural networks learn for themselves?'
}
projects = {
'seq2feature': ('seq2feature', 'competitive-ai-safety', 'A 5.3 MB probe predicts which sparse autoencoder features fire in Gemma 2 9B, using only text as input.', '''## Can we predict internal features from text?

A sparse autoencoder (SAE) reads a model’s activations. Could a small model predict the features it would find, even when you only have the text?

## Method

I trained a probe on 2,000 selected features from a GemmaScope SAE at layer 20 of Gemma 2 9B. The probe learns from the teacher’s feature scores during training. The quantized version runs on a CPU and takes just the text at inference time.

## Results

On held-out documents, **95.6% of the probe’s five highest-ranked predictions** were features that fired in the teacher. A bag-of-words baseline scored 84% on the same measure.

A second test asks whether the probe can distinguish spans where a given feature fires from spans where it stays inactive. The probe achieved a per-concept AUC of 0.90, compared with 0.75 for the bag-of-words baseline.

## Limits

The teacher can activate many features on one span. High precision among five predictions tells us little about the features the probe missed. The probe can only predict features selected for training, and the teacher itself is an imperfect measure of the concepts we care about.

[Code, trained probe and experiments](https://github.com/patrickod32/seq2feature) · [Leaderboard](https://github.com/patrickod32/seq2feature/blob/HEAD/LEADERBOARD.md)'''),
'landed-writes': ('Landed Writes','measuring-impact-landed-writes','A method for measuring how RMSNorm scales the contributions of individual attention heads and neurons to a transformer’s residual stream.', '''## What happens to a write after normalization?

Two neurons can write the same value into the residual stream at different points in a transformer, yet the next components may read those contributions at very different scales.

## Method

For a particular token, take the value a component writes to coordinate *i*. Divide it by the RMSNorm denominator for the full residual vector, then multiply by the learned gain for that coordinate.

    landed_i = write_i × gain_i / rms

Every contribution to the same coordinate at that read shares the same scaling factor. That makes it possible to separate the observed normalized value into contributions from individual writers.

## Results

In the Mistral 7B measurements described in the article, early-layer writes could be amplified by a factor of 176. At that scale, a write of 0.001 contributes 0.176 after normalization. The accompanying notebooks also examine scaling in Llama 3.1 8B and Llama 3.2 1B.

## Limits

This calculation describes a particular forward pass. Removing a neuron can change the normalization factor and the downstream computation. To test what would happen without that neuron, we need a separate intervention.

[Read the paper](https://github.com/patrickod32/landed_writes/blob/HEAD/Logit%20Attribution%20Through%20Landed%20Writes%20To%20The%20Residual.pdf) · [Experiment notebooks](https://github.com/patrickod32/landed_writes)''')
}
