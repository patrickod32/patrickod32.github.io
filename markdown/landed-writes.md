# Landed Writes

By [Patrick O’Donnell](https://patrickodonnell.ie/) · [Web version](https://patrickodonnell.ie/landed-writes.html)

A method for measuring how RMSNorm scales the contributions of individual attention heads and neurons to a transformer’s residual stream.

## What happens to a write after normalization?

Two neurons can write the same value into the residual stream at different points in a transformer, yet the next components may read those contributions at very different scales.

## Method

For a particular token, take the value a component writes to coordinate *i*. Divide it by the RMSNorm denominator for the full residual vector, then multiply by the learned gain for that coordinate.

    landed_i = write_i × gain_i / rms

Every contribution to the same coordinate at that read shares the same scaling factor. That makes it possible to separate the observed normalized value into contributions from individual writers.

## Results

In the Mistral 7B measurements described in the article, early-layer writes could be amplified by a factor of 176. At that scale, a write of 0.001 contributes 0.176 after normalization. The accompanying notebooks also examine scaling in Llama 3.1 8B and Llama 3.2 1B.

## Limits

This calculation describes a particular forward pass. Removing a neuron can change the normalization factor and the downstream computation. To test what would happen without that neuron, we need a separate intervention.

[Read the paper](https://github.com/patrickod32/landed_writes/blob/HEAD/Logit%20Attribution%20Through%20Landed%20Writes%20To%20The%20Residual.pdf) · [Experiment notebooks](https://github.com/patrickod32/landed_writes)

[The AI Safety Puzzle Everyone Avoids: How To Measure Impact, Not Intent.](https://patrickodonnell.ie/measuring-impact-landed-writes.html)
