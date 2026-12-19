# Adaptive Twin-Scale Composite Luminance Suite for Siril

**By [GH Astroimaging](https://ghastroimaging.ddns.net)**

A pair of standalone Python GUI scripts for **Siril (1.4+)** that build a data-driven **Composite Luminance** master from stretched, starless narrowband channels (`Hα`, `OIII`, and `SII`) and benchmark the output objectively against alternative blending methods.

> **A Learner’s Notebook, Not a Textbook:** These tools were written as part of an ongoing personal learning journey in narrowband astrophotography. For the full processing workflow, step-by-step Siril manual recipes, mathematical derivations, and benchmark tables, read the complete guide at **[GH Astroimaging — Composite Luminance Guide](https://ghastroimaging.ddns.net/Adaptive_L_Comp.html)** *(note: the full guide is visible to logged-in users on the site - registration is completely free)*.

---

## Why Use a Composite Luminance Master?

Separating **structure** (luminance) from **colour** (chrominance) allows you to push fine nebular contrast without introducing colour blotches—while leaving you free to mix expressive colour palettes (`SHO`, `ForaxX`, etc.). However, standard ways of building luminance come with trade-offs:

* **Using `Hα` Alone:** Keeps background sky clean, but loses sharp shock fronts and inner cavities where `OIII` or `SII` are locally stronger than `Hα`.
* **Unweighted Blending:** Captures multi-channel detail, but allows heavy shot noise from weaker `OIII` and `SII` channels to flood dark sky.
* **Single-Scale Blur Masking:** Protects empty sky from noise, but smears out delicate shock-front filaments.

**`Adaptive_L_Comp.py`** resolves this by automatically finding **two** optimal Gaussian scales for each secondary channel—a tight radius (`R_fine`) for sharp shock fronts and a wide radius (`R_coarse`) for diffuse clouds—combining them into a noise-gated twin-scale self-mask.

---

## What’s Included

* **`Adaptive_L_Comp.py` — Data-Driven Composite Luminance Builder:**
  1. Separates dark sky from nebular signal via robust `MAD` statistics and measures relative channel noise using a discrete Laplacian filter.
  2. Reads your FITS optical plate scale (`"/px`, or prompts if missing) to find the optimal fine filament radius (`2"–22"` knee sweep) and coarse cloud radius (`20"–80"` 2D FFT autocorrelation) independently for each secondary channel.
  3. Combines the twin-scale self-masked secondaries onto your chosen unmasked anchor (`Hα`, `OIII`, or `SII`) using a non-clipping `Screen` blend (`L_comp_adaptive.fit`).
  4. Optionally applies a structure-preserving local-contrast edge-masked polish (`L_comp_adaptive_polished.fit`).
* **`Benchmark_L_Comp.py` — Statistical Luminance Benchmark (`2 to 8` Variants):**
  Compares `2 to 8` luminance FITS files across identical anchor-derived sky and nebula masks—reporting `Sky Noise (MAD)`, `Raw Sharpness (1 px Sobel)`, `Structural Sharpness (2.0 px Filtered Sobel)`, `Nebula SNR`, `Edge-to-Noise Ratio (ENR)`, `P99.9` peak, and `Clipped (%)` to `.csv` and `.md`.

---

## Installation & Quick Start (Siril 1.4+)

1. Download `Adaptive_L_Comp.py` and `Benchmark_L_Comp.py` into your Siril scripts directory (**Siril → Preferences → Scripts**).
2. Click **Scripts → Refresh Scripts** (or restart Siril) and open **`Adaptive_L_Comp.py`** under **Scripts → Python Scripts**.
3. Load your **stretched, starless** 32-bit FITS masters (`Hα`, `OIII`, `SII`), choose your structural anchor channel, and click **Analyse Channels & Build L_comp**.

---

## Words of Caution: Known Compromises

* **Avoid Heavy Pre-Denoising:** `R_fine` optimisation assumes your stretched masters still contain measurable pixel-scale shot grain (`r = 0`). If a channel was already heavily denoised prior to stretching, min-max curve normalisation can over-weight tiny relative noise drops against edge sharpness loss.
* **Keep Sky Pedestals Low (`≤ 0.03`):** Multiplicative self-masking (`I_sec × Envelope`) suppresses sky noise quadratically only when the background sky pedestal sits close to zero. Stretching secondary channels with a high grey background (`≥ 0.15`) will lift the final sky floor.
* **Leave Highlight Headroom (`P99.9 ≤ 0.85–0.90`):** Non-clipping `Screen` blending prevents hard saturation (`0.000%` clipping), but its concave curve still compresses highlight contrast when bright cores overlap.
* **Stage 4 Polish Thresholds:** The optional edge-masked polish uses fixed calibration constants (`deadzone = 0.0015`, `gain = 80.0`) tuned for standard `0.0–1.0` stretches—avoid stacking heavy extra luminance denoising on top of `_polished.fit` later in your workflow.

---

## Support & License

* **Website & Full Guide:** [GH Astroimaging — Composite Luminance Guide](https://ghastroimaging.ddns.net/Adaptive_L_Comp.html) *(requires a free logged-in user account on the site; feedback and bug reports are also welcome via GitHub Issues)*.
* **Support:** If you find these tools helpful, you can support future open-source scripts via the **Donate with PayPal** button inside either GUI window.
* **License:** Licensed under the **MIT License** — see [LICENSE](LICENSE) for details.
