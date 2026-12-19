import os
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter, sobel
import base64
import webbrowser

LOGO_PNG_B64 = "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"
PAYPAL_DONATE_URL = "https://www.paypal.com/ncp/payment/52FH92KCJVM48"
PAYPAL_DONATE_IMG = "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"

try:
    import sirilpy as s
    HAS_SIRILPY = True
except ImportError:
    HAS_SIRILPY = False

def load_fits_2d(filepath):
    """Load a 2D FITS image normalized to 0.0 - 1.0 float32 + header."""
    with fits.open(filepath) as hdul:
        primary = hdul.__getitem__(0)
        data = np.squeeze(primary.data).astype(np.float32)
        header = primary.header
    if data.ndim == 3:
        data = data.__getitem__(0)
    if np.nanmax(data) > 2.0:
        data = data / 65535.0
    data = np.nan_to_num(data, nan=0.0, posinf=1.0, neginf=0.0)
    return np.clip(data, 0.0, 1.0), header

def save_fits_2d(filepath, data, header):
    """Save a 2D float32 FITS file preserving FITS metadata."""
    hdu = fits.PrimaryHDU(data.astype(np.float32), header=header)
    hdu.writeto(filepath, overwrite=True)

def get_plate_scale(header):
    """Extract exact arcsec/px from FITS header, or return None if unavailable."""
    if "CDELT1" in header:
        val = abs(float(header["CDELT1"])) * 3600.0
        if val > 0:
            return val
    if "CD1_1" in header and "CD1_2" in header:
        val = np.hypot(float(header["CD1_1"]), float(header["CD1_2"])) * 3600.0
        if val > 0:
            return val
    if "FOCALLEN" in header and "XPIXSZ" in header:
        fl = float(header["FOCALLEN"])
        px = float(header["XPIXSZ"])
        if fl > 0 and px > 0:
            return 206.265 * px / fl
    return None

def discrete_laplacian_noise(img, mask):
    """Compute robust 1.4826 * MAD of discrete Laplacian strictly inside mask."""
    center = img[1:-1, 1:-1]
    neighbors = 0.25 * (
        img[:-2, 1:-1] + img[2:, 1:-1] + img[1:-1, :-2] + img[1:-1, 2:]
    )
    lap = center - neighbors
    sub_mask = mask[1:-1, 1:-1]
    vals = lap[sub_mask]
    if vals.size == 0:
        return 0.0
    med = np.median(vals)
    mad = np.median(np.abs(vals - med))
    return float(1.4826 * mad)

def sobel_sharpness(img, mask):
    """Compute mean Sobel gradient magnitude inside nebula mask."""
    gx = sobel(img, axis=1)
    gy = sobel(img, axis=0)
    grad = np.hypot(gx, gy)
    vals = grad[mask]
    return float(np.mean(vals)) if vals.size > 0 else 0.0

def build_masks(anchor, secondary):
    """Separate dark sky background from real nebula emission using robust MAD."""
    combined = np.maximum(anchor, secondary)
    med = np.median(combined)
    mad = np.median(np.abs(combined - med))
    sigma_bg = 1.4826 * mad

    sky_mask = combined <= (med + 2.0 * sigma_bg)
    nebula_mask = combined >= (med + 4.5 * sigma_bg)

    if np.mean(sky_mask) < 0.05:
        sky_mask = combined <= np.percentile(combined, 15)
    if np.mean(nebula_mask) < 0.05:
        nebula_mask = combined >= np.percentile(combined, 75)
    return sky_mask, nebula_mask

def compute_characteristic_cloud_radius(secondary, sky_mask, plate_scale):
    """Measure 1/e spatial autocorrelation radius of nebula clouds via 2D FFT."""
    bg_level = float(np.median(secondary[sky_mask])) if np.any(sky_mask) else float(np.median(secondary))
    signal = np.maximum(0.0, secondary - bg_level)
    if float(np.max(signal)) <= 1e-7:
        return max(2, int(round(35.0 / plate_scale)))

    # Zero-mean normalized signal on cropped central 75% to avoid border edge artifacts
    h, w = signal.shape
    y0, y1 = h // 8, h - h // 8
    x0, x1 = w // 8, w - w // 8
    patch = signal[y0:y1, x0:x1]
    patch = patch - np.mean(patch)

    f_img = np.fft.rfft2(patch)
    acf = np.fft.irfft2(f_img * np.conj(f_img), s=patch.shape)
    peak = float(acf[0, 0])
    if peak <= 1e-12:
        return max(2, int(round(35.0 / plate_scale)))
    acf = acf / peak

    # Sample horizontal and vertical 1D autocorrelation profiles out to 100 px
    max_lag = min(100, patch.shape[0] // 4, patch.shape[1] // 4)
    profile_y = acf[:max_lag, 0]
    profile_x = acf[0, :max_lag]
    radial_acf = 0.5 * (profile_x + profile_y)

    # Find 1/e (0.3679) characteristic decay radius
    target = np.exp(-1.0)
    below = np.where(radial_acf <= target)[0]
    if below.size > 0:
        r_char = int(below.__getitem__(0))
    else:
        r_char = max_lag

    min_r = max(2, int(round(20.0 / plate_scale)))
    max_r = max(min_r + 1, int(round(80.0 / plate_scale)))
    return int(np.clip(r_char, min_r, max_r))

def find_optimal_radii(secondary, anchor, plate_scale, sec_name, anchor_name, log_fn, progress_fn, p_start, p_end):
    """Find interior-optimum R_fine (noise/sharpness knee) & R_coarse (FFT cloud scale)."""
    sky_mask, nebula_mask = build_masks(anchor, secondary)
    anchor_sky_noise = discrete_laplacian_noise(anchor, sky_mask)
    raw_sky_noise = discrete_laplacian_noise(secondary, sky_mask)

    fine_arcsec_grid = np.arange(2.0, 23.0, 1.0)
    fine_candidates = np.unique(
        np.clip(np.round(fine_arcsec_grid / plate_scale), 2, 40)
    ).astype(int)

    # Baseline (unblurred r=0) noise and sharpness of raw secondary channel
    noise_0 = raw_sky_noise + 1e-10
    sharp_0 = sobel_sharpness(secondary, nebula_mask) + 1e-10

    noise_curve = []
    sharp_curve = []
    total_steps = len(fine_candidates) + 1

    for idx, r in enumerate(fine_candidates):
        frac = p_start + (p_end - p_start) * ((idx + 1) / total_steps)
        progress_fn(f"{sec_name} (1:1 full-res): testing fine scale {int(r)} px...", frac)

        blurred = gaussian_filter(secondary, sigma=float(r))
        # Evaluate noise & sharpness directly on the self-masking envelope + gated product
        gated = secondary * blurred
        noise_curve.append(discrete_laplacian_noise(blurred, sky_mask) / noise_0)
        sharp_curve.append(sobel_sharpness(gated, nebula_mask) / sharp_0)

    # Kneedle / maximum-distance-to-chord elbow on normalized (Noise Suppression vs. Sharpness Retention)
    n_arr = np.array(noise_curve, dtype=np.float64)
    s_arr = np.array(sharp_curve, dtype=np.float64)

    # Normalize both curves to [0, 1] across the tested candidate span
    n_norm = (n_arr - np.min(n_arr)) / (np.max(n_arr) - np.min(n_arr) + 1e-10)
    s_norm = (s_arr - np.min(s_arr)) / (np.max(s_arr) - np.min(s_arr) + 1e-10)

    # Trade-off utility: high sharpness retention + low residual noise (max distance below diagonal)
    # At optimal knee, noise has dropped steeply while sharpness remains high: utility = s_norm - n_norm
    # Weight noise suppression slightly stronger when channel is much noisier than anchor
    noise_ratio = np.clip(raw_sky_noise / (anchor_sky_noise + 1e-10), 1.0, 4.0)
    w_noise = 0.50 + 0.10 * (noise_ratio - 1.0)
    utility = (1.0 - w_noise) * s_norm + w_noise * (1.0 - n_norm)

    best_f_idx = int(np.argmax(utility))
    best_fine = int(fine_candidates.__getitem__(best_f_idx))

    progress_fn(f"{sec_name}: measuring FFT spatial cloud scale...", p_end)
    best_coarse = compute_characteristic_cloud_radius(secondary, sky_mask, plate_scale)

    log_fn(f"--- {sec_name} Full-Res Analysis (vs. {anchor_name} Anchor | Scale: {plate_scale:.3f}\"/px) ---")
    log_fn(f"  Raw Sky Noise (MAD) : {raw_sky_noise:.6f}  ({anchor_name} ref: {anchor_sky_noise:.6f} | Ratio: {noise_ratio:.2f}x)")
    log_fn(f"  Optimal R_fine      : {best_fine} px  ({best_fine * plate_scale:.1f}\")")
    log_fn(f"  Optimal R_coarse    : {best_coarse} px  ({best_coarse * plate_scale:.1f}\")\n")
    return best_fine, best_coarse

def apply_edge_masked_polish(l_comp, smooth_sigma=1.5, feather_sigma=4.0):
    """Structure-preserving local-contrast luminance polish (S * ~M + L * M)."""
    l_smooth = gaussian_filter(l_comp, sigma=float(smooth_sigma))
    edge_raw = np.abs(l_comp - l_smooth)
    edge_blur = gaussian_filter(edge_raw, sigma=float(feather_sigma))
    edge_mask = np.clip((edge_blur - 0.0015) * 80.0, 0.0, 1.0)
    return np.clip(l_smooth * (1.0 - edge_mask) + l_comp * edge_mask, 0.0, 1.0)

def screen_blend(a, b):
    return 1.0 - (1.0 - a) * (1.0 - b)

class AdaptiveLCompGUI:
    def __init__(self, root, siril_conn=None, initial_dir=None):
        self.root = root
        self.siril = siril_conn
        self.work_dir = initial_dir or os.getcwd()

        self.root.title("Adaptive Twin-Scale Composite Luminance")
        self.root.geometry("720x740")
        self.root.resizable(True, True)

        self.ha_var = tk.StringVar()
        self.oiii_var = tk.StringVar()
        self.sii_var = tk.StringVar()
        self.anchor_var = tk.StringVar(value="Ha")
        self.out_var = tk.StringVar(value=os.path.join(self.work_dir, "L_comp_adaptive.fit"))
        self.scale_override_var = tk.StringVar(value="")
        self.load_in_siril_var = tk.BooleanVar(value=True)

        # Optional Structure-Preserving Edge-Masked Polish settings
        self.apply_polish_var = tk.BooleanVar(value=False)
        self.smooth_sigma_var = tk.DoubleVar(value=1.5)
        self.feather_sigma_var = tk.DoubleVar(value=4.0)
        self.status_var = tk.StringVar(value="Ready.")

        self._build_ui()

    def _build_ui(self):
        top_bar = tk.Frame(self.root)
        top_bar.pack(fill="x", padx=12, pady=(10, 6))

        try:
            raw_logo = tk.PhotoImage(data=LOGO_PNG_B64)
            self._title_icon = raw_logo.subsample(5, 5)
            self._header_logo = raw_logo.subsample(2, 2)
            self.root.iconphoto(True, self._title_icon)
            tk.Label(top_bar, image=self._header_logo).pack(side="left", padx=(0, 10))
        except Exception:
            pass

        title_col = tk.Frame(top_bar)
        title_col.pack(side="left", fill="x", expand=True)
        tk.Label(
            title_col,
            text="Data-Driven Twin-Scale Composite Luminance Builder",
            font=("TkDefaultFont", 11, "bold"),
            anchor="w",
        ).pack(anchor="w")
        tk.Label(
            title_col,
            text="Select stretched, starless FITS masters and choose the structural anchor channel:",
            fg="#444444",
            anchor="w",
        ).pack(anchor="w")

        frame = tk.Frame(self.root)
        frame.pack(fill="x", padx=12)
        frame.columnconfigure(1, weight=1)

        self._add_file_row(frame, 0, "Ha Master:", self.ha_var, save=False)
        self._add_file_row(frame, 1, "OIII Master:", self.oiii_var, save=False)
        self._add_file_row(frame, 2, "SII Master:", self.sii_var, save=False)
        self._add_file_row(frame, 3, "Output L_comp FITS:", self.out_var, save=True)

        # Anchor Channel Selector
        anchor_frame = tk.Frame(self.root)
        anchor_frame.pack(fill="x", padx=12, pady=(8, 4))

        tk.Label(
            anchor_frame,
            text="Structural Anchor Channel (Unmasked):",
            font=("TkDefaultFont", 9, "bold"),
        ).pack(side="left")

        for ch in ("Ha", "OIII", "SII"):
            tk.Radiobutton(
                anchor_frame,
                text=ch,
                variable=self.anchor_var,
                value=ch,
                padx=8,
            ).pack(side="left")

        # Optional Plate Scale & Auto-Load
        opt_frame = tk.Frame(self.root)
        opt_frame.pack(fill="x", padx=12, pady=4)

        tk.Label(opt_frame, text="Plate Scale Override (\"/px, blank = auto):").pack(side="left")
        tk.Entry(opt_frame, textvariable=self.scale_override_var, width=8).pack(side="left", padx=(6, 16))

        if self.siril is not None:
            tk.Checkbutton(
                opt_frame,
                text="Open result in Siril automatically",
                variable=self.load_in_siril_var,
            ).pack(side="left")

        # Optional Edge-Masked Polish Panel (with Sliders aligned right + helper text)
        polish_box = tk.LabelFrame(
            self.root,
            text="Optional Post-Blend Structure-Preserving Polish (Saves extra _polished.fit)",
            padx=10,
            pady=8,
        )
        polish_box.pack(fill="x", padx=12, pady=6)

        tk.Checkbutton(
            polish_box,
            text="Apply Local-Contrast Edge-Masked Smoothing (calms sky grain, protects sharp edges)",
            variable=self.apply_polish_var,
        ).pack(anchor="w", pady=(0, 4))

        s_row1 = tk.Frame(polish_box)
        s_row1.pack(fill="x", pady=(4, 4))
        lbl_box1 = tk.Frame(s_row1)
        lbl_box1.pack(side="left", fill="x", expand=True)
        tk.Label(
            lbl_box1,
            text="Background Grain Smooth Radius (px):",
            font=("TkDefaultFont", 9, "bold"),
            anchor="w",
        ).pack(anchor="w")
        tk.Label(
            lbl_box1,
            text="Targets 1-2 px shot grain in flat sky & diffuse clouds (1.5 px default).",
            fg="#555555",
            font=("TkDefaultFont", 8),
            anchor="w",
        ).pack(anchor="w")
        tk.Scale(
            s_row1,
            variable=self.smooth_sigma_var,
            from_=0.5,
            to=4.0,
            resolution=0.25,
            orient="horizontal",
            length=210,
        ).pack(side="right", padx=(10, 0))

        s_row2 = tk.Frame(polish_box)
        s_row2.pack(fill="x", pady=(4, 0))
        lbl_box2 = tk.Frame(s_row2)
        lbl_box2.pack(side="left", fill="x", expand=True)
        tk.Label(
            lbl_box2,
            text="Edge Mask Feather Width (px):",
            font=("TkDefaultFont", 9, "bold"),
            anchor="w",
        ).pack(anchor="w")
        tk.Label(
            lbl_box2,
            text="Softens transition boundary around shock fronts & dust pillars (4.0 px default).",
            fg="#555555",
            font=("TkDefaultFont", 8),
            anchor="w",
        ).pack(anchor="w")
        tk.Scale(
            s_row2,
            variable=self.feather_sigma_var,
            from_=1.5,
            to=10.0,
            resolution=0.5,
            orient="horizontal",
            length=210,
        ).pack(side="right", padx=(10, 0))

        # Action Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=8)

        self.run_btn = tk.Button(
            btn_frame,
            text="Analyse Channels & Build L_comp",
            command=self.start_processing,
            bg="#2b6cb0",
            fg="white",
            font=("TkDefaultFont", 10, "bold"),
            padx=14,
            pady=6,
        )
        self.run_btn.pack(side="left", padx=6)

        tk.Button(btn_frame, text="Close", command=self.root.destroy, padx=12, pady=6).pack(side="left", padx=6)

        try:
            self._paypal_img = tk.PhotoImage(data=PAYPAL_DONATE_IMG)
            tk.Button(
                btn_frame,
                image=self._paypal_img,
                command=lambda: webbrowser.open(PAYPAL_DONATE_URL),
                bd=0,
                cursor="hand2",
            ).pack(side="left", padx=8)
        except Exception:
            tk.Button(
                btn_frame,
                text="Support via PayPal",
                command=lambda: webbrowser.open(PAYPAL_DONATE_URL),
                fg="#003087",
                padx=12,
                pady=6,
            ).pack(side="left", padx=6)


        # Progress Bar & Status Line
        prog_frame = tk.Frame(self.root)
        prog_frame.pack(fill="x", padx=12, pady=(2, 6))

        self.progress_bar = ttk.Progressbar(prog_frame, orient="horizontal", mode="determinate", maximum=100)
        self.progress_bar.pack(fill="x")

        tk.Label(prog_frame, textvariable=self.status_var, anchor="w", fg="#2b6cb0").pack(fill="x", pady=(2, 0))

        tk.Label(self.root, text="Analysis & Diagnostic Output:", anchor="w").pack(fill="x", padx=12)
        self.log_box = scrolledtext.ScrolledText(self.root, height=11, font=("Courier", 9))
        self.log_box.pack(fill="both", expand=True, padx=12, pady=(2, 12))

    def _add_file_row(self, parent, row, label_text, var, save=False):
        tk.Label(parent, text=label_text, anchor="w", width=18).grid(row=row, column=0, sticky="w", pady=4)
        tk.Entry(parent, textvariable=var).grid(row=row, column=1, sticky="ew", padx=6, pady=4)
        cmd = (lambda: self._save_file(var)) if save else (lambda: self._browse_file(var))
        tk.Button(parent, text="Browse...", command=cmd, width=9).grid(row=row, column=2, pady=4)

    def _browse_file(self, var):
        path = filedialog.askopenfilename(
            initialdir=self.work_dir,
            title="Select Stretched Starless FITS Master",
            filetypes=[("FITS files", "*.fit *.fits *.fts"), ("All files", "*.*")],
        )
        if path:
            var.set(path)
            self.work_dir = os.path.dirname(path)
            if os.path.basename(self.out_var.get()) == "L_comp_adaptive.fit":
                self.out_var.set(os.path.join(self.work_dir, "L_comp_adaptive.fit"))

    def _save_file(self, var):
        path = filedialog.asksaveasfilename(
            initialdir=self.work_dir,
            initialfile="L_comp_adaptive.fit",
            defaultextension=".fit",
            filetypes=[("FITS files", "*.fit *.fits"), ("All files", "*.*")],
        )
        if path:
            var.set(path)

    def log(self, msg):
        self.root.after(0, self._append_log, msg)

    def _append_log(self, msg):
        self.log_box.insert(tk.END, msg + "\n")
        self.log_box.see(tk.END)

    def update_progress(self, msg, fraction):
        pct = max(0.0, min(100.0, fraction * 100.0))
        self.root.after(0, self._set_progress_ui, msg, pct)
        if self.siril is not None:
            try:
                self.siril.update_progress(msg, max(0.0, min(1.0, fraction)))
            except Exception:
                pass

    def _set_progress_ui(self, msg, pct):
        self.progress_bar.configure(value=pct)
        self.status_var.set(f"{msg} ({pct:.0f}%)")

    def start_processing(self):
        paths = {
            "Ha": self.ha_var.get().strip(),
            "OIII": self.oiii_var.get().strip(),
            "SII": self.sii_var.get().strip(),
        }
        out_path = self.out_var.get().strip()
        anchor_name = self.anchor_var.get()

        if not all(os.path.isfile(p) for p in paths.values()):
            messagebox.showerror("Missing Input Files", "Please select valid FITS files for Ha, OIII, and SII.")
            return
        if not out_path:
            messagebox.showerror("Missing Output Path", "Please specify an output filename for L_comp.")
            return

        self.run_btn.config(state="disabled", text="Analysing...")
        self.log_box.delete("1.0", tk.END)
        self.update_progress("Starting analysis...", 0.0)
        threading.Thread(
            target=self._run_worker,
            args=(paths, anchor_name, out_path),
            daemon=True,
        ).start()

    def _run_worker(self, paths, anchor_name, out_path):
        try:
            self.update_progress("Loading stretched starless FITS masters...", 0.05)
            self.log("Loading stretched starless FITS masters...")
            ha, ha_hdr = load_fits_2d(paths.get("Ha"))
            oiii, oiii_hdr = load_fits_2d(paths.get("OIII"))
            sii, sii_hdr = load_fits_2d(paths.get("SII"))

            if ha.shape != oiii.shape or ha.shape != sii.shape:
                raise ValueError(f"Dimension mismatch: Ha={ha.shape}, OIII={oiii.shape}, SII={sii.shape}")

            channels = {"Ha": ha, "OIII": oiii, "SII": sii}
            headers = {"Ha": ha_hdr, "OIII": oiii_hdr, "SII": sii_hdr}

            anchor_img = channels.get(anchor_name)
            header = headers.get(anchor_name).copy()

            override_txt = self.scale_override_var.get().strip()
            if override_txt:
                plate_scale = float(override_txt)
                if plate_scale <= 0:
                    raise ValueError("Manual plate scale override must be greater than 0 arcsec/px.")
                self.log(f"Using manual plate scale override: {plate_scale:.3f}\"/px")
            else:
                plate_scale = get_plate_scale(header)
                if plate_scale is None:
                    self.update_progress("Plate scale missing - manual input required.", 0.0)
                    self.log("WARNING: No WCS or focal-length/pixel-size metadata found in FITS header.")
                    self.root.after(
                        0,
                        lambda: messagebox.showwarning(
                            "Plate Scale Required",
                            "No optical plate scale metadata (CDELT1, CD1_1/CD1_2, or FOCALLEN/XPIXSZ) "
                            "was found in the FITS header.\n\n"
                            "Please enter your image plate scale in arcsec/px in the 'Plate Scale Override' "
                            "box and click 'Analyse Channels & Build L_comp' again.",
                        ),
                    )
                    return
                self.log(f"Detected plate scale: {plate_scale:.3f}\"/px")

            self.log(f"Anchor channel selected: {anchor_name} (Unmasked)\n")

            sec_names = [ch for ch in ("Ha", "OIII", "SII") if ch != anchor_name]
            gated_secondaries = []
            radii_summary = []

            for idx, sec_name in enumerate(sec_names):
                p_start = 0.10 + idx * 0.35
                p_end = p_start + 0.35
                sec_img = channels.get(sec_name)
                r_fine, r_coarse = find_optimal_radii(
                    sec_img, anchor_img, plate_scale, sec_name, anchor_name,
                    self.log, self.update_progress, p_start, p_end
                )

                self.update_progress(f"Applying Twin-Scale blurs to {sec_name} ({r_fine}/{r_coarse} px)...", p_end)
                env = screen_blend(
                    gaussian_filter(sec_img, sigma=float(r_fine)),
                    gaussian_filter(sec_img, sigma=float(r_coarse)),
                )
                gated_secondaries.append(sec_img * env)
                radii_summary.append((sec_name, r_fine, r_coarse))

            self.update_progress("Blending Composite Luminance and saving raw FITS...", 0.85)
            self.log("Computing Screen blend across anchor and twin-scale gated secondaries...")
            sec_combined = screen_blend(gated_secondaries.pop(0), gated_secondaries.pop(0))
            l_comp = np.clip(screen_blend(anchor_img, sec_combined), 0.0, 1.0)

            header["HISTORY"] = f"Adaptive Twin-Scale L_comp (Anchor={anchor_name}, Scale={plate_scale:.3f} arcsec/px)"
            for sec_name, r_f, r_c in radii_summary:
                header["HISTORY"] = f"{sec_name} radii: R_fine={r_f}px, R_coarse={r_c}px"

            save_fits_2d(out_path, l_comp, header)
            self.log(f"Saved raw benchmark L_comp: {out_path}")
            final_load_path = out_path

            # Optional Post-Blend Structure-Preserving Edge-Masked Polish
            if self.apply_polish_var.get():
                smooth_sig = float(self.smooth_sigma_var.get())
                feather_sig = float(self.feather_sigma_var.get())
                self.update_progress(f"Applying Edge-Masked Polish (smooth={smooth_sig}px, feather={feather_sig}px)...", 0.93)
                self.log(f"Applying Edge-Masked Polish (Smooth={smooth_sig}px, Feather={feather_sig}px)...")

                l_polished = apply_edge_masked_polish(l_comp, smooth_sig, feather_sig)
                base, ext = os.path.splitext(out_path)
                polished_path = f"{base}_polished{ext or '.fit'}"

                pol_hdr = header.copy()
                pol_hdr["HISTORY"] = f"Edge-Masked Polish: Smooth={smooth_sig}px, Feather={feather_sig}px"
                save_fits_2d(polished_path, l_polished, pol_hdr)
                self.log(f"Saved polished showcase L_comp: {polished_path}")
                final_load_path = polished_path

            self.update_progress("Complete!", 1.0)
            self.log("\nALL DONE!")

            if self.siril is not None and self.load_in_siril_var.get():
                self.siril.cmd(f'load "{final_load_path}"')
                summary_str = ", ".join(f"{n}: {rf}/{rc}px" for n, rf, rc in radii_summary)
                self.siril.log(
                    f"Adaptive L_comp complete (Anchor={anchor_name} | {summary_str})",
                    color=s.LogColor.GREEN,
                )

            if self.siril is not None:
                try:
                    self.siril.reset_progress()
                except Exception:
                    pass

        except Exception as exc:
            self.log(f"\nERROR: {exc}")
            self.update_progress("Error occurred.", 0.0)
            self.root.after(0, lambda: messagebox.showerror("Processing Error", str(exc)))
        finally:
            self.root.after(0, lambda: self.run_btn.config(state="normal", text="Analyse Channels & Build L_comp"))

if __name__ == "__main__":
    siril_conn = None
    initial_wd = os.getcwd()

    if HAS_SIRILPY:
        try:
            siril_conn = s.SirilInterface()
            siril_conn.connect()
            initial_wd = siril_conn.get_siril_wd()
        except Exception:
            siril_conn = None

    root = tk.Tk()
    app = AdaptiveLCompGUI(root, siril_conn=siril_conn, initial_dir=initial_wd)
    root.mainloop()
