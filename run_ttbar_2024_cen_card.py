#!/usr/bin/env python3

import ROOT
ROOT.gSystem.Load("libHiggsAnalysisCombinedLimit")

from TwoDAlphabet.twoDalphabet import TwoDAlphabet

twoD = TwoDAlphabet(
    "ttbar2024_cen_fit",
    "ttbar2024_cen_fit/runConfig.json",
    loadPrevious=True
)

subset = twoD.ledger

print("Making card with full ledger.")
print("Regions:", subset.GetRegions())
print("Processes:", subset.GetProcesses())

twoD.MakeCard(subset, "flat_rpf_area")
print("Card made in ttbar2024_cen_fit/flat_rpf_area")
