# Alle Grafiken aus figs*.py unter dem Namen, den {{FIG:name}} im HTML benutzt.
# Eigene Datei, damit build.py und tools/i18n.py (Wörterliste i18n/<lang>/figs.json) dieselbe Liste lesen.
import figs, figs2, figs3, figs4, figs5, figs6, figs7, figs8, figs9
F = {"signals": figs.fig_signals, "arch": figs.fig_arch, "levels": figs.fig_levels,
     "timeline": figs.fig_timeline, "modes": figs.fig_modes, "pp_ch2": figs2.pp_ch2,
     "eastwest": figs2.fig_eastwest, "waves": figs2.fig_waves, "fold": figs2.fig_fold,
     "leopanel": figs3.fig_leopanel, "readings": figs3.fig_readings,
     "fxroute": figs4.fig_fxroute, "echoes": figs4.fig_echoes, "comb": figs4.fig_comb, "shift": figs4.fig_shift,
     "loopgain": figs4.fig_loopgain, "safety": figs4.fig_safety, "pan": figs4.fig_pan,
     "zeitebenen": figs5.fig_zeitebenen, "matrix9": figs5.fig_matrix9, "riser": figs5.fig_riser, "boegen": figs5.fig_boegen,
     "motiv": figs6.fig_motiv, "ctrl10": figs6.fig_ctrl10, "pegel": figs6.fig_pegel, "weg": figs6.fig_weg,
     "suche": figs6.fig_suche, "pp_ch10": figs6.pp_ch10,
     "a01": figs7.fig_a01, "a02clip": figs7.fig_a02clip, "a02route": figs7.fig_a02route,
     "pp_stp01": figs8.pp_stp01, "pp_stp01_groove": figs8.pp_stp01_groove, "pp_stp01_drywet": figs8.pp_stp01_drywet, "pp_stp01_lpg": figs8.pp_stp01_lpg, "stp01_spek": figs8.fig_stp01_spek, "pp_stp02": figs8.pp_stp02, "pp_stp03": figs8.pp_stp03,
     "daw_session": figs9.fig_daw_session, "pp_daw": figs9.pp_daw}
