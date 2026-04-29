#!/usr/bin/env python3

import ROOT
ROOT.gSystem.Load("libHiggsAnalysisCombinedLimit")

from TwoDAlphabet.twoDalphabet import TwoDAlphabet

twoD = TwoDAlphabet(
    "ttbar2024_cen_fit",
    "ttbar_2024_cen_config.json",
    loadPrevious=False
)

print("TwoDAlphabet object created successfully")
