# Machine learning

Read when the work trains, evaluates, serves or monitors a model, or uses PyTorch. Apps that call a language model: `llm-apps.md`.

## Before a model

1. What decision changes, who acts, and what does each kind of mistake cost? 2. Beat a simple rule or average first. 3. Is there enough labelled data that looks like real use? 4. Can the result be checked and undone? If two answers are no, say that ML does not fit yet.

## Data

- Split by time or by entity, never at random when rows are related. Fit scalers and encoders on training data only.
- Leakage check: would this value be known at prediction time? A suspiciously good score is leakage until shown otherwise.
- Version data, labels, code, config and seed together. Validate schema, ranges and missing values, and fail loudly.

## Evaluate

Pick the metric from the cost of mistakes. Compare with the baseline and the current model on the same frozen set, show slices (region, device, language, small groups) and an uncertainty range, and check calibration when scores are used as probabilities. State the threshold and why.

## Serve and watch

- The same feature code in training and serving, or a test that compares them.
- Set input checks, timeouts and a fallback. Roll out in shadow, then a small share, with a tested rollback to the last model.
- Watch input drift, score spread, delayed real results, latency and cost. Name who gets the alert and what triggers retraining.
- Load only trusted model files: pickle and joblib run code. Prefer safetensors, or `weights_only=True`.

## PyTorch

- Order: `zero_grad`, forward, loss, `backward`, clip, `step`. `model.train()` and `model.eval()` at the right times; `torch.inference_mode()` for evaluation.
- Seed every source, log versions, save model, optimizer, scheduler and step.
- Shapes: print or assert them at module edges. Wrong device: move model and batch once, at the top.
- Out of memory: smaller batch, mixed precision, gradient accumulation or checkpointing, and no stored loss tensors (use `.item()`). `empty_cache()` rarely fixes the cause.
- "Modified by an in-place operation": replace the in-place change. "Backward a second time": find the kept graph before using `retain_graph`.
- NaN loss: lower the rate, check inputs and logs of zero, use anomaly detection for one run.
- Speed: data loader workers and pinned memory first, then `torch.compile`, measured after warm-up.
