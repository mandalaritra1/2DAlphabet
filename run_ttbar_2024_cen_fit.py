#!/usr/bin/env python3

import ROOT
ROOT.gSystem.Load("libHiggsAnalysisCombinedLimit")

from TwoDAlphabet.twoDalphabet import TwoDAlphabet

twoD = TwoDAlphabet(
    "ttbar2024_cen_fit",
    "ttbar2024_cen_fit/runConfig.json",
    loadPrevious=True
)

twoD.MLfit(
    "flat_rpf_area",
    rMin=-10,
    rMax=10,
    verbosity=1
)
