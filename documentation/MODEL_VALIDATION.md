# Model validation protocol

1. Define the target and forecast horizon before examining test results.
2. Create chronological train, validation and untouched test splits.
3. Prevent look-ahead, survivorship, selection and data-snooping bias.
4. Compare against simple baselines.
5. Use walk-forward evaluation where appropriate.
6. Report sample count, confidence intervals and calibration.
7. Test stability across assets, periods and market regimes.
8. Include fees, spreads and slippage only when supported by credible assumptions; do not imply a simulated result is executable.
9. Record all experiments, parameters and random seeds.
10. Treat a 20,000-run simulation as a computational count, not proof of accuracy.
