# Neuron models from scratch: LIF and Hodgkin-Huxley

*Gargi Bannur · BSc Neuroscience, UCL · [month] 2027*

> **Template:** replace every line in *italics* or [brackets] with your own words once the notebooks are done. Keep it short: a reader should get the point in 60 seconds.

## Question
*One or two sentences. Example: How do two classic neuron models turn a constant input current into spikes, and why do they respond so differently near threshold?*

## What I built
- A leaky integrate-and-fire (LIF) neuron simulated with Euler's method, validated against the analytical firing rate I derived by hand.
- A Hodgkin-Huxley (HH) neuron built from its sodium, potassium and leak currents.
- [Your extension from notebook 3.]

## Key results
![LIF f-I curve](figures/lif_fI.png)

*One sentence on what this figure shows.*

![HH action potential](figures/hh_spike.png)

*One sentence: what the m, h and n gates do during a spike.*

![HH f-I curve](figures/hh_fI.png)

*One sentence: HH jumps from 0 to ~50 Hz at ~6.2 uA/cm^2 (type II), whereas LIF rises from zero (type I-like).*

## Derivation
*Paste your neat derivation of the LIF inter-spike interval here (Markdown supports LaTeX: `$$ ... $$`).*

## What I learned / what I'd do next
*Three bullet points. Example: Euler with dt = 1 ms overestimates the rate by X%; next I would add noise or adaptation, or connect neurons into a network.*

## Run it
```bash
pip install -r requirements.txt
jupyter notebook notebooks/
```

## References
- Dayan, P. & Abbott, L. F. (2001). *Theoretical Neuroscience*, chapters 5-6. MIT Press.
- Hodgkin, A. L. & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *J Physiol* 117, 500-544.
- Neuromatch Academy, Computational Neuroscience course, W2D3 (Biological Neuron Models).
